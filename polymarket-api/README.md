# Polymarket API trading helper

Official `py_clob_client_v2` in `.venv` (Python 3.12). Config: `.env` (secret — chmod 600, git-ignored).

## Account model (verified)
- `POLY_PK` — key exported from Polymarket Settings. Its own address (`0xDCD0…a162`) is a **signer only and holds nothing**.
- `POLY_FUNDER` — deposit/proxy wallet that actually holds positions + cash (`0x2213…68B5`).
- `POLY_SIG_TYPE="3"` — POLY_1271 (new deposit-wallet model; only type that sees the balance).
  `poly.py` auto-probes 3/1/2 if the configured type reports $0, so a stale copy of `.env` cannot silently show an empty portfolio.
- L2 API creds auto-derived on first run → `.creds.json` (secret, git-ignored).

## Commands
```
.venv/bin/python poly.py total                        # positions value + cash
.venv/bin/python poly.py creds | balance | positions | orders
.venv/bin/python poly.py search "<words>"             # markets -> token_ids
.venv/bin/python poly.py book <token_id>
.venv/bin/python poly.py buy  <token_id> <price> <size> [--market] [--dry-run]
.venv/bin/python poly.py sell ...                     # same, SELL side
.venv/bin/python poly.py cancel <order_id> | cancel-market <condition_id> | cancel-all
```

Notes: prices 0–1; `size` = shares; min order ~$1; `--dry-run` signs locally without sending.
When copying this project to another machine/agent, copy the **current** `.env` (watch out: syncing in the reverse direction silently reverts fixes — check `grep POLY_FUNDER .env` shows `0x2213…`).
