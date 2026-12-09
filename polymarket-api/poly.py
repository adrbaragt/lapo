#!/usr/bin/env python3
"""Polymarket trading helper (CLOB API via py_clob_client_v2).

Read .env first: POLY_PK is the ONLY secret. Never commit it.

Account model (verified for this account): POLY_PK signs from a signer EOA
that holds NOTHING; funds/positions live on the deposit/proxy wallet in
POLY_FUNDER, reachable only with signature_type=3 (POLY_1271). get_client()
auto-probes signature types when the configured one shows zero balance, so a
stale .env cannot silently report $0.

Usage examples (use .venv/bin/python):
  python poly.py creds                 # derive L2 API creds, show signer address
  python poly.py total                 # portfolio total = positions + cash
  python poly.py balance               # USDC cash balance + allowances
  python poly.py search "fed rate"     # find markets + token ids (Gamma)
  python poly.py market <condition_id> # CLOB market info
  python poly.py book <token_id>       # price + midpoint + top of book
  python poly.py positions             # current positions (data-api v2)
  python poly.py orders                # open orders
  python poly.py buy  <token_id> <price> <size> [--market] [--dry-run]
  python poly.py sell <token_id> <price> <size> [--market] [--dry-run]
  python poly.py cancel <order_id>
  python poly.py cancel-market <condition_id>
  python poly.py cancel-all
"""
import argparse
import json
import os
import sys
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
HOST = os.environ.get("POLY_HOST", "https://clob.polymarket.com")
CHAIN_ID = 137
GAMMA = "https://gamma-api.polymarket.com"
DATA_API = "https://data-api.polymarket.com"
UA = {"User-Agent": "poly-helper/1.0"}


def load_env():
    path = os.path.join(HERE, ".env")
    if os.path.exists(path):
        with open(path) as fh:
            for line in fh:
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, _, v = line.partition("=")
                os.environ.setdefault(k.strip(), v.strip().strip("'\""))


def die(msg):
    print("ERROR:", msg, file=sys.stderr)
    sys.exit(1)


def _mk_client(pk, funder, sig_type, creds=None):
    from py_clob_client_v2 import ClobClient
    c = ClobClient(HOST, chain_id=CHAIN_ID, key=pk, signature_type=sig_type, funder=funder)
    if creds is not None:
        c.set_api_creds(creds)
    return c


def _collateral_usd(client):
    from py_clob_client_v2 import AssetType
    from py_clob_client_v2.clob_types import BalanceAllowanceParams
    try:
        ba = client.get_balance_allowance(BalanceAllowanceParams(asset_type=AssetType.COLLATERAL))
        return int(ba.get("balance") or 0) / 1e6
    except Exception:
        return 0.0


def get_client(need_auth=True):
    """Build a configured client. When a funder is set, auto-probe the
    signature type that actually sees the collateral balance (stale-config
    protection), falling back to the configured value."""
    load_env()
    pk = os.environ.get("POLY_PK", "")
    funder = os.environ.get("POLY_FUNDER", "") or None
    want = int(os.environ.get("POLY_SIG_TYPE", "1" if funder else "0"))
    if need_auth and not pk:
        die("POLY_PK missing — fill .env (see README).")
    if not need_auth:
        from py_clob_client_v2 import ClobClient
        return ClobClient(HOST, chain_id=CHAIN_ID)
    creds = _load_or_derive_creds(pk)
    if not funder:
        return _mk_client(pk, None, 0, creds)
    order, seen = [], set()
    for st in (want, 3, 1, 2):
        if st not in seen and st != 0:
            seen.add(st)
            order.append(st)
    best, best_bal = want, -1.0
    for st in order:
        bal = _collateral_usd(_mk_client(pk, funder, st, creds))
        if bal > best_bal:
            best, best_bal = st, bal
        if bal > 0:
            break
    if best != want:
        print(f"note: POLY_SIG_TYPE={want} shows $0 balance; auto-switched to {best}", file=sys.stderr)
    return _mk_client(pk, funder, best, creds)


def _load_or_derive_creds(pk):
    from py_clob_client_v2 import ApiCreds
    cache = os.path.join(HERE, ".creds.json")
    if os.path.exists(cache):
        with open(cache) as fh:
            return ApiCreds(**json.load(fh))
    client = _mk_client(pk, None, 0)
    creds = client.create_or_derive_api_key()
    if not creds or not getattr(creds, "api_key", None):
        raise RuntimeError("server refused to create/derive API creds (check POLY_PK)")
    with open(cache, "w") as fh:
        json.dump({"api_key": creds.api_key, "api_secret": creds.api_secret,
                   "api_passphrase": creds.api_passphrase}, fh)
    os.chmod(cache, 0o600)
    return creds


def http_json(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def _positions():
    load_env()
    funder = os.environ.get("POLY_FUNDER", "")
    if not funder:
        die("POLY_FUNDER missing in .env (deposit wallet address, NOT the key's address).")
    data = http_json(f"{DATA_API}/v2/positions?user={funder}&limit=100")
    if isinstance(data, dict):
        data = data.get("data") or data.get("positions") or []
    return data


def cmd_creds(_args):
    load_env()
    client = get_client(need_auth=False)
    from py_clob_client_v2 import ClobClient
    signer = ClobClient(HOST, chain_id=CHAIN_ID, key=os.environ["POLY_PK"]).get_address()
    print("L1 signer address (holds nothing):", signer)
    print("POLY_FUNDER (portfolio wallet)   :", os.environ.get("POLY_FUNDER"))
    print("API creds cached in .creds.json (secret — do not commit).")
    print("Server reachable:", client.get_ok())


def cmd_balance(_args):
    from py_clob_client_v2 import AssetType
    from py_clob_client_v2.clob_types import BalanceAllowanceParams
    client = get_client()
    print(json.dumps(client.get_balance_allowance(BalanceAllowanceParams(asset_type=AssetType.COLLATERAL)),
                     indent=2, default=str))


def cmd_total(_args):
    pos = _positions()
    value = sum(float(p.get("current_value") or 0) for p in pos)
    cash = _collateral_usd(get_client())
    print(f"positions ({len(pos)}): ${value:,.2f}")
    print(f"cash: ${cash:,.2f}")
    print(f"TOTAL: ${value + cash:,.2f}")


def cmd_search(args):
    q = urllib.parse.quote(" ".join(args.query))
    data = http_json(f"{GAMMA}/public-search?q={q}&limit_per_type=8")
    events = data.get("events") or []
    if not events:
        print("no results")
        return
    for ev in events:
        print(f"\n== EVENT: {ev.get('title')}  slug={ev.get('slug')}")
        for m in (ev.get("markets") or []):
            print(f"   [{m.get('question')}]")
            print(f"      condition_id={m.get('conditionId') or m.get('condition_id')}  closed={m.get('closed')}  "
                  f"prices={m.get('outcomePrices') or m.get('outcome_prices')}")
            print(f"      token_ids={m.get('clobTokenIds') or m.get('clob_token_ids')}")


def cmd_market(args):
    client = get_client(need_auth=False)
    print(json.dumps(client.get_market(args.condition_id), indent=2, default=str)[:3000])


def cmd_book(args):
    client = get_client(need_auth=False)
    out = {"token_id": args.token_id,
           "price": client.get_price(args.token_id, "BUY"),
           "midpoint": client.get_midpoint(args.token_id)}
    book = client.get_order_book(args.token_id)
    out["bids_top5"] = [vars(b) for b in (getattr(book, "bids", None) or [])[:5]]
    out["asks_top5"] = [vars(a) for a in (getattr(book, "asks", None) or [])[:5]]
    print(json.dumps(out, indent=2, default=str))


def cmd_positions(_args):
    for p in _positions():
        print(f"{float(p.get('current_size') or 0):>10.2} sh @avg {p.get('avg_price')}  cur {p.get('current_price')}  "
              f"value ${float(p.get('current_value') or 0):.2f}  pnl {p.get('percent_pnl')}%  "
              f"[{p.get('outcome')}] {p.get('title')}  token={p.get('token_id')}")


def cmd_orders(_args):
    print(json.dumps(get_client().get_open_orders(), indent=2, default=str))


def cmd_order(args):
    from py_clob_client_v2 import OrderArgs, MarketOrderArgs, OrderType
    client = get_client()
    side = "BUY" if args.cmd == "buy" else "SELL"
    if args.market:
        oargs = MarketOrderArgs(token_id=args.token_id, amount=args.price, side=side)
        order = client.create_market_order(oargs, order_type=OrderType.FOK)
    else:
        oargs = OrderArgs(token_id=args.token_id, price=args.price, size=args.size, side=side)
        order = client.create_order(oargs)
    if args.dry_run:
        print(order)
        print("[dry-run] order built and signed, NOT sent.")
        return
    ot = OrderType.FOK if args.market else OrderType.GTC
    print(json.dumps(client.post_order(order, ot), indent=2, default=str))


def cmd_cancel(args):
    print(json.dumps(get_client().cancel_order(args.order_id), indent=2, default=str))


def cmd_cancel_market(args):
    print(json.dumps(get_client().cancel_market_orders(market=args.condition_id), indent=2, default=str))


def cmd_cancel_all(_args):
    print(json.dumps(get_client().cancel_all(), indent=2, default=str))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("creds")
    sub.add_parser("total")
    sub.add_parser("balance")
    sp = sub.add_parser("search"); sp.add_argument("query", nargs="+")
    sp = sub.add_parser("market"); sp.add_argument("condition_id")
    sp = sub.add_parser("book"); sp.add_argument("token_id")
    sub.add_parser("positions")
    sub.add_parser("orders")
    for name in ("buy", "sell"):
        sp = sub.add_parser(name)
        sp.add_argument("token_id")
        sp.add_argument("price", type=float, help="limit price 0.0-1.0 (or USDC amount with --market)")
        sp.add_argument("size", type=float, nargs="?", default=None)
        sp.add_argument("--market", action="store_true", help="market order (FOK), price = USDC to spend / shares to sell")
        sp.add_argument("--dry-run", action="store_true")
    sp = sub.add_parser("cancel"); sp.add_argument("order_id")
    sp = sub.add_parser("cancel-market"); sp.add_argument("condition_id")
    sub.add_parser("cancel-all")
    args = ap.parse_args()
    handlers = {"creds": cmd_creds, "total": cmd_total, "balance": cmd_balance, "search": cmd_search,
                "market": cmd_market, "book": cmd_book, "positions": cmd_positions,
                "orders": cmd_orders, "buy": cmd_order, "sell": cmd_order,
                "cancel": cmd_cancel, "cancel-market": cmd_cancel_market, "cancel-all": cmd_cancel_all}
    handlers[args.cmd](args)


if __name__ == "__main__":
    main()
