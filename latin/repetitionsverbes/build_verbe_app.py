#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Génère conjugaisons_verbes.html — application autonome d'entraînement sur
LES FORMES FLÉCHIES de 10 verbes (AMARE, LEGERE, DELERE, AUDIRE, CAPERE + les
verbes déponents IMITARI, VERERI, UTI, BLANDIRI, PATI).

Principe (miroir de latin/voc/build_vocab_app.py pour le vocabulaire) :
  - un seul fichier HTML, données JSON embarquées, fonctionne hors-ligne ;
  - questions UNIQUEMENT latin -> français (QCM à sélections multiples) ;
  - une forme latine ambiguë a PLUSIEURS équivalents français : l'élève doit
    tous les cocher, puis lancer la correction avec le bouton « Valider »
    (choix erronés ou oubliés en rouge, corrects en vert) ;
  - renforcement adaptatif identique à l'app vocabulaire : chaque erreur
    double le poids d'une forme, chaque réussite le divise par deux
    (bornes 0.1 -> 32 ; fragile >= 4, bien acquis <= 0.25) ;
  - réglages et progression persistés dans localStorage (aucun serveur).

Écran d'accueil : mode d'apprentissage (QCM = reconnaissance ; Mémoire = rappel
actif, défaut) · verbe (10 + « les 5 déponents » + « tous », défaut tous) · temps
(Réguliers = indicatif/subjonctif/impératif/infinitif, ou Tous, défaut
Réguliers) · voix (actif/passif/tous, défaut tous) · nb questions
(10/20/30, défaut 20) · entraînement adaptatif · réglages (son, thème).

Mode Mémoire (progression adaptative séparée du QCM) : l'app affiche le verbe
au minimum (« Amo »), décompte visible de 5 s sautable par un tap, puis la
fiche complète — « amo, as, amare, amavi, amatum — aimer » — et l'élève se
note : « acquis » (fréquence ÷4), « revoir » (inchangée) ou « non acquis » (×2).
Les formes principales viennent des CONJUGATIONS des scripts gen_<verbe>.py.

Les formes, analyses et traductions viennent des scripts gen_<verbe>.py des
répertoires voisins (source unique de vérité : rien n'est dupliqué ici).

Usage : python3 build_verbe_app.py
Sorties : conjugaisons_verbes.html + app/index.html (copie prête à publier)
          + <repo>/verbes/index.html (lien court GitHub Pages :
            https://adrbaragt.github.io/lapo/verbes/)
"""
import contextlib
import importlib.util
import io
import json
import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = BASE_DIR                                   # les 5 dossiers de verbes sont voisins
VERBS = ["AMARE", "LEGERE", "DELERE", "AUDIRE", "CAPERE",
         "IMITARI", "VERERI", "UTI", "BLANDIRI", "PATI"]
DEPONENTS = ["IMITARI", "VERERI", "UTI", "BLANDIRI", "PATI"]   # groupe « déponents »
OUT = "conjugaisons_verbes.html"

MODES_REGULIERS = ("Ind.", "Subj.", "Imper.", "Inf.")   # « Réguliers »
# (le reste = participes et supins -> mode « Tous »)


def _load(verb):
    path = os.path.join(ROOT, verb, f"gen_{verb.lower()}.py")
    spec = importlib.util.spec_from_file_location(f"gen_{verb.lower()}", path)
    mod = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):   # silence l'auto-validation
        spec.loader.exec_module(mod)
    return mod


def build_entries():
    """forme -> entrée app : variantes d'affichage + analyses + traductions."""
    gmap = {}
    with contextlib.redirect_stdout(io.StringIO()):   # silence l'auto-validation
        for v in VERBS:
            m = MODS[v]
            for form, opts in m._full_form_map().items():
                for t, p, pron in opts:
                    gmap.setdefault(form, set()).add((v, t, p, pron))
    entrees = []
    for form in sorted(gmap):
        analyses = []
        for v, t, p, pron in sorted(gmap[form]):
            m = MODS[v]
            name = t.split(". ", 1)[1] if ". " in t else t
            analyses.append({
                "v": v,
                "l": f"{m._mode_label(t)} {name} / {m.PERSON_NAME[p]}",
                "t": m._trad(pron, t, p),
                "c": "reg" if t.startswith(MODES_REGULIERS) else "div",
                "x": "pas" if "passif" in t else "act",
            })
        entrees.append({
            "f": form,
            "vs": [x.strip() for x in form.split(" / ")],
            "a": analyses,
        })
    return entrees


MODS = {v: _load(v) for v in VERBS}


def build_memo(entrees):
    """Cartes du mode Mémoire : lemme → 5 formes principales + sens français.
    Tout est dérivé des scripts gen_<verbe>.py : les formes viennent des mêmes
    CONJUGATIONS que les fiches PDF, le sens de la traduction de l'infinitif."""
    cartes = []
    for v in VERBS:
        c = MODS[v].CONJUGATIONS
        try:
            raw = [c["Ind. Present"][1][0], c["Ind. Present"][2][0],
                   c["Inf. Present"][0][0], c["Ind. Parfait"][1][0],
                   c["Supin. Accusatif"][0][0]]
            # variante courte devant un doublet « x / y » (2e sg des déponents)
            pp = [x.split(" / ")[0] for x in raw]
        except KeyError as err:
            print(f"  !! {v} : forme principale manquante ({err})", file=sys.stderr)
            continue
        inf = pp[2]
        trad = next((a["t"] for e in entrees if e["f"] == inf for a in e["a"]
                     if a["v"] == v and a["x"] == "act"
                     and a["l"].startswith("Inf. Present")), None)
        cartes.append({"v": v, "w": pp[0][:1].upper() + pp[0][1:], "inf": inf,
                       "pp": ", ".join(pp), "trad": trad})
    return cartes


def build():
    entrees = build_entries()

    # validation de cohérence
    souci = 0
    for e in entrees:
        if not e["a"]:
            print(f"  !! aucune analyse pour {e['f']}", file=sys.stderr); souci += 1
        for a in e["a"]:
            if a["t"] in ("?", "", None):
                print(f"  !! traduction manquante {e['f']} -> {a['v']} {a['l']}",
                      file=sys.stderr); souci += 1
    multi = sum(1 for e in entrees if len({a['t'] for a in e['a']}) > 1)

    cartes = build_memo(entrees)
    for c in cartes:
        if not c["trad"]:
            print(f"  !! sens français manquant pour {c['v']} (infinitif {c['inf']})",
                  file=sys.stderr); souci += 1

    data = {"verbes": VERBS, "groupes": {"deponents": DEPONENTS},
            "cartes": cartes, "entrees": entrees,
            "meta": {"source": "gen_<verbe>.py — verbes actifs (AMARE…CAPERE) "
                               "+ déponents (IMITARI…PATI)",
                     "nb_formes": len(entrees), "nb_multi": multi}}
    html = TEMPLATE.replace("__DATA__",
                            json.dumps(data, ensure_ascii=False,
                                       separators=(",", ":")))
    out = os.path.join(BASE_DIR, OUT)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    app_dir = os.path.join(BASE_DIR, "app")
    os.makedirs(app_dir, exist_ok=True)
    with open(os.path.join(app_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    # lien court GitHub Pages : <repo>/verbes/index.html
    raccourci = os.path.join(os.path.dirname(os.path.dirname(BASE_DIR)), "verbes")
    os.makedirs(raccourci, exist_ok=True)
    with open(os.path.join(raccourci, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    print(f"✔ {OUT} généré ({len(html):,} octets) + app/index.html + verbes/index.html — "
          f"{len(entrees)} formes, {multi} formes à équivalents multiples, "
          f"{len(cartes)} cartes Mémoire"
          + (f" — {souci} SOUCI(S)" if souci else ""))


# ---------------------------------------------------------------------------
# Gabarit de l'application (miroir de latin/voc/vocabulaire_9e-10e.html)
# ---------------------------------------------------------------------------
TEMPLATE = r"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">
<!-- iOS : comportement « app » plein écran + pas de détection d'appels -->
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="Latin verbes">
<meta name="format-detection" content="telephone=no,address=no,email=no">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#eef2ff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0b1120" media="(prefers-color-scheme: dark)">
<title>Latin 9ᵉ &amp; 10ᵉ — Conjugaisons</title>
<script>
/* Applique le thème AVANT le premier rendu (évite le flash clair/sombre) */
try{ var _t=(JSON.parse(localStorage.getItem("verbes.settings.v1")||"{}")||{}).theme||"auto";
  if(_t!=="auto") document.documentElement.setAttribute("data-theme",_t); }catch(e){}
</script>
<style>
  :root{
    color-scheme:light dark;
    --bg:#0f172a; --card:#ffffff; --field:#ffffff; --ink:#0f172a; --muted:#64748b;
    --bg1:#eef2ff; --bg2:#f8fafc;
    --accent:#4338ca; --accent2:#6366f1; --ok:#16a34a; --okbg:#dcfce7; --okink:#14532d;
    --ko:#dc2626; --kobg:#fee2e2; --koink:#7f1d1d; --line:#e2e8f0; --pill:#eef2ff;
  }
  /* Mode sombre : suit le système, sauf choix explicite via Réglages */
  @media (prefers-color-scheme: dark){ :root:not([data-theme="light"]){
    --card:#111a2e; --field:#182442; --ink:#e8edf9; --muted:#93a3bd;
    --bg1:#0b1120; --bg2:#131c31; --line:#27324d; --pill:#243055;
    --accent:#a5b4fc; --accent2:#818cf8; --ok:#4ade80; --okbg:#153a21; --okink:#bbf7d0;
    --ko:#f87171; --kobg:#3d171a; --koink:#fecaca;
  }}
  :root[data-theme="dark"]{
    --card:#111a2e; --field:#182442; --ink:#e8edf9; --muted:#93a3bd;
    --bg1:#0b1120; --bg2:#131c31; --line:#27324d; --pill:#243055;
    --accent:#a5b4fc; --accent2:#818cf8; --ok:#4ade80; --okbg:#153a21; --okink:#bbf7d0;
    --ko:#f87171; --kobg:#3d171a; --koink:#fecaca;
  }
  *{box-sizing:border-box}
  html,body{margin:0;padding:0}
  html{ -webkit-text-size-adjust:100%; text-size-adjust:100%; }
  body{
    font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
    background:linear-gradient(160deg,var(--bg1) 0%,var(--bg2) 40%);
    color:var(--ink); min-height:100vh; -webkit-tap-highlight-color:transparent;
    /* iOS : pas de délai de tap 300ms, pas de zoom double-tap, pas de sur-défilement */
    touch-action:manipulation; overscroll-behavior-y:none;
    -webkit-user-select:none; user-select:none;
  }
  /* Les éléments interactifs n'héritent pas de la sélection texte */
  button{ -webkit-tap-highlight-color:transparent; touch-action:manipulation; font-family:inherit; }
  .wrap{max-width:760px;margin:0 auto;padding:20px 16px 48px}
  header{text-align:center;margin:8px 0 20px}
  header .kicker{color:var(--accent);font-weight:700;letter-spacing:.08em;font-size:12px;text-transform:uppercase}
  header h1{margin:4px 0 2px;font-size:24px}
  header p{margin:0;color:var(--muted);font-size:14px}
  .card{background:var(--card);border:1px solid var(--line);border-radius:18px;
        box-shadow:0 8px 30px rgba(15,23,42,.06);padding:20px;margin:16px 0}
  fieldset{border:0;margin:0 0 18px;padding:0}
  legend{font-weight:800;font-size:15px;margin:0 0 10px;padding:0;color:var(--ink)}
  .grid{display:flex;flex-wrap:wrap;gap:8px}
  .chk{position:relative}
  .chk input{position:absolute;opacity:0;pointer-events:none}
  .chk label{display:inline-flex;align-items:center;gap:6px;padding:9px 14px;border:1.5px solid var(--line);
       border-radius:999px;background:var(--field);cursor:pointer;font-size:14px;font-weight:600;user-select:none;transition:.12s}
  .chk input:checked + label{background:var(--pill);border-color:var(--accent2);color:var(--accent)}
  .chk label:hover{border-color:var(--accent2)}
  .tiny{font-size:12px;color:var(--muted);font-weight:600;margin-left:6px}
  .rowlinks{display:flex;gap:10px;margin-top:8px}
  .link-btn{background:none;border:0;color:var(--accent2);font-weight:700;cursor:pointer;font-size:13px;padding:0}
  .btn-start{display:block;width:100%;margin-top:6px;padding:20px;font-size:22px;font-weight:800;color:#fff;
     background:linear-gradient(135deg,#4338ca,#6366f1);border:0;border-radius:16px;cursor:pointer;
     box-shadow:0 10px 24px rgba(67,56,202,.35)}
  .btn-start:active{transform:translateY(1px)}
  .warn{color:var(--ko);font-weight:700;font-size:14px;text-align:center;min-height:18px;margin-top:10px}
  /* quiz */
  .topbar{display:flex;justify-content:space-between;align-items:center;color:var(--muted);font-weight:700;font-size:14px;margin-bottom:6px}
  .progress{height:8px;background:var(--line);border-radius:999px;overflow:hidden;margin:6px 0 18px}
  .progress>i{display:block;height:100%;background:linear-gradient(90deg,var(--accent),var(--accent2));width:0;transition:width .3s}
  .latin{font-size:clamp(30px,9vw,52px);font-weight:800;text-align:center;margin:26px 0 4px;line-height:1.15}
  .latin .pos{display:block;font-size:13px;color:var(--muted);font-weight:700;margin-bottom:6px;text-transform:uppercase;letter-spacing:.06em}
  .think{text-align:center;color:var(--muted);font-weight:700;height:56px;display:flex;align-items:center;justify-content:center;gap:8px}
  .dots i{width:8px;height:8px;background:var(--accent2);border-radius:50%;display:inline-block;margin:0 2px;animation:b 1s infinite}
  .dots i:nth-child(2){animation-delay:.2s}.dots i:nth-child(3){animation-delay:.4s}
  @keyframes b{0%,100%{opacity:.2;transform:translateY(0)}50%{opacity:1;transform:translateY(-4px)}}
  /* Accessibilité + économie CPU : aucune animation si l'utilisateur le demande */
  @media (prefers-reduced-motion: reduce){
    .dots i{animation:none;opacity:.6}
    .progress>i{transition:none}
    .opt,.chk label{transition:none}
  }
  .opts{display:grid;gap:12px;margin-top:14px}
  .opt{padding:16px;font-size:18px;font-weight:700;text-align:left;border:2px solid var(--line);border-radius:14px;
       background:var(--field);cursor:pointer;transition:.12s;color:var(--ink)}
  .opt:hover:not(:disabled){border-color:var(--accent2)}
  .opt:disabled{cursor:default}
  .opts.locked .opt{pointer-events:none} /* après la correction : le tap traverse et passe à la suite */
  .opt.sel{background:var(--pill);border-color:var(--accent2);color:var(--accent)}
  .opt.ok{background:var(--okbg);border-color:var(--ok);color:var(--okink)}
  .opt.ko{background:var(--kobg);border-color:var(--ko);color:var(--koink)}
  .opt.ko.miss{border-style:dashed} /* bonne réponse oubliée */
  /* série de bonnes réponses (streak) */
  .streak{color:var(--accent);font-weight:800;white-space:nowrap}
  /* écran résultat : formes à revoir */
  .missesTitle{text-align:left;font-weight:800;font-size:14px;margin:2px 0 8px}
  .misses{text-align:left;margin:0 0 6px;padding:0;list-style:none}
  .misses li{display:flex;justify-content:space-between;align-items:baseline;gap:12px;padding:10px 12px;
             border:1px solid var(--line);border-radius:12px;margin-bottom:8px;background:var(--field)}
  .misses .la{font-weight:800}
  .misses .fr{color:var(--muted);font-weight:600;text-align:right}
  .btn2{display:block;width:100%;margin-top:12px;padding:15px;font-size:17px;font-weight:800;color:var(--accent);
     background:var(--pill);border:1.5px solid var(--accent2);border-radius:14px;cursor:pointer}
  .btn2:active{transform:translateY(1px)}
  .feedback{text-align:center;font-weight:800;min-height:24px;height:auto;margin-top:10px}
  .feedback.good{color:var(--ok)} .feedback.bad{color:var(--ko)}
  .ans{margin-top:6px;font-size:15px;font-weight:700;line-height:1.5;color:var(--ink)}
  .ans .anl{color:var(--muted);font-weight:600;font-size:12px}
  .hint{color:var(--muted);font-size:13px;font-weight:700;text-align:center;min-height:16px;margin-top:10px}
  /* mode Mémoire : compte à rebours, révélation, auto-évaluation */
  .memoCount{text-align:center;margin:14px 0 2px}
  .memoCount .num{font-size:56px;font-weight:900;color:var(--accent);line-height:1;font-variant-numeric:tabular-nums}
  .mbar{height:8px;background:var(--line);border-radius:999px;overflow:hidden;margin:12px auto 0;max-width:280px}
  .mbar>i{display:block;height:100%;background:linear-gradient(90deg,var(--accent),var(--accent2));width:100%;transition:width 1s linear}
  .memoReveal{text-align:left;margin-top:12px}
  .mrow{display:flex;justify-content:space-between;align-items:baseline;gap:12px;padding:10px 12px;
        border:1px solid var(--line);border-radius:12px;margin-bottom:8px;background:var(--field)}
  .mrow .la{font-weight:800}
  .mrow .fr{color:var(--muted);font-weight:600;text-align:right}
  .mgrid{display:flex;flex-direction:column;gap:14px;margin-top:16px}
  .mbtn{width:100%;margin:0;padding:18px 6px;line-height:1.2;font-size:17px;font-weight:800;border-radius:14px;border:2px solid transparent;cursor:pointer;color:#fff;box-sizing:border-box}
  .mbtn.ok{background:var(--ok);border-color:var(--ok)}
  .mbtn.warn{background:#f59e0b;border-color:#d97706;color:#3b2500}
  .mbtn.ko{background:var(--ko);border-color:var(--ko)}
  .mbtn:active{transform:translateY(1px)}
  @media (prefers-reduced-motion: reduce){ .mbar>i{transition:none} }
  /* score */
  .score{text-align:center}
  .score .big{font-size:64px;font-weight:900;margin:6px 0}
  .score .msg{font-size:18px;color:var(--muted);font-weight:700;margin-bottom:18px}
  .hidden{display:none!important}
  footer{text-align:center;color:var(--muted);font-size:12px;margin-top:24px}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div class="kicker">Conjugaisons latines — Forum 9ᵉ &amp; 10ᵉ</div>
    <h1>AMARE · LEGERE · DELERE · AUDIRE · CAPERE · DÉPONENTS</h1>
    <p id="subtitle">Reconnais chaque forme latine et donne tous ses équivalents français</p>
  </header>

  <!-- ============ ÉCRAN 1 : CONFIGURATION ============ -->
  <section id="screen-config">
    <div class="card">
      <fieldset>
        <legend>🧠 Mode d'apprentissage</legend>
        <div class="grid" id="modeList"></div>
        <div class="tiny" id="modeHint" style="margin-left:0;margin-top:8px"></div>
      </fieldset>

      <fieldset>
        <legend>📖 Verbe</legend>
        <div class="grid" id="verbList"></div>
      </fieldset>

      <fieldset id="fsTemps">
        <legend>⏳ Temps</legend>
        <div class="grid" id="tempsList"></div>
      </fieldset>

      <fieldset id="fsVoix">
        <legend>🗣️ Voix</legend>
        <div class="grid" id="voixList"></div>
      </fieldset>

      <fieldset>
        <legend>🔢 Nombre de questions</legend>
        <div class="grid" id="countList"></div>
      </fieldset>

      <fieldset>
        <legend>🎯 Entraînement adaptatif</legend>
        <div class="grid" style="align-items:center">
          <div class="chk">
            <input type="checkbox" id="adaptive" checked>
            <label for="adaptive">Priorité à mes erreurs</label>
          </div>
          <button class="link-btn" id="resetProg" type="button">Réinitialiser la progression</button>
        </div>
        <div class="tiny" id="adaptHint" style="margin-left:0;margin-top:8px">Chaque erreur double la fréquence d'une forme, chaque réussite la divise par deux — jusqu'à 10× moins souvent pour une forme bien acquise.</div>
        <div class="tiny" id="progStatus" style="margin-top:8px"></div>
        <button class="btn2 hidden" id="reviseWeak" type="button">🎯 Réviser mes formes fragiles</button>
      </fieldset>

      <fieldset>
        <legend>⚙️ Réglages</legend>
        <div class="grid" style="align-items:center">
          <div class="chk"><input type="checkbox" id="sound" checked><label for="sound">🔊 Son</label></div>
          <div class="chk"><input type="radio" name="theme" id="th_auto" value="auto" checked><label for="th_auto">🌗 Auto</label></div>
          <div class="chk"><input type="radio" name="theme" id="th_light" value="light"><label for="th_light">☀️ Clair</label></div>
          <div class="chk"><input type="radio" name="theme" id="th_dark" value="dark"><label for="th_dark">🌙 Sombre</label></div>
        </div>
      </fieldset>

      <button class="btn-start" id="startBtn" type="button">Démarrer</button>
      <div class="warn" id="configWarn"></div>
    </div>
  </section>

  <!-- ============ ÉCRAN 2 : QUIZ ============ -->
  <section id="screen-quiz" class="hidden">
    <div class="card">
      <div class="topbar"><span id="qCount">Question 1 / 20</span><span id="qStreak" class="streak"></span><span id="qType"></span></div>
      <div class="progress"><i id="progBar"></i></div>
      <div class="latin"><span class="pos" id="qPos"></span><span id="qLatin">…</span></div>
      <div class="think" id="think"><span>Réfléchis…</span><span class="dots"><i></i><i></i><i></i></span></div>
      <div class="memoCount hidden" id="memoCount"><span class="num" id="countNum">5</span><div class="mbar"><i id="countBar"></i></div></div>
      <div class="memoReveal hidden" id="memoReveal"></div>
      <div class="mgrid hidden" id="memoBtns">
        <button class="mbtn ok" id="mbtnOk" type="button">Acquis</button>
        <button class="mbtn warn" id="mbtnWarn" type="button">Revoir</button>
        <button class="mbtn ko" id="mbtnKo" type="button">Non acquis</button>
      </div>
      <div class="opts hidden" id="opts"></div>
      <button class="btn-start hidden" id="validBtn" type="button">Valider</button>
      <div class="feedback" id="feedback"></div>
      <div class="hint" id="tapHint"></div>
    </div>
  </section>

  <!-- ============ ÉCRAN 3 : SCORE ============ -->
  <section id="screen-score" class="hidden">
    <div class="card score">
      <p class="kicker" style="color:var(--accent);font-weight:700;letter-spacing:.08em;font-size:12px;text-transform:uppercase">Résultat</p>
      <div class="big" id="scoreBig">0 / 0</div>
      <div class="msg" id="scoreMsg"></div>
      <div class="hint" id="scoreStreak" style="margin-bottom:12px"></div>
      <div class="missesTitle hidden" id="missesTitle">📝 Formes à revoir</div>
      <ul class="misses hidden" id="missesList"></ul>
      <button class="btn2 hidden" id="reviseBtn" type="button">🎯 Réviser ces formes</button>
      <button class="btn-start" id="againBtn" type="button">🔁 Recommencer</button>
    </div>
  </section>

  <footer>Application autonome — données des fiches de conjugaison embarquées (fonctionne hors-ligne).</footer>
</div>

<script>
const DATA = __DATA__;
const ENTREE = DATA.entrees || [];
const VERBES = DATA.verbes || [];
const GRP = DATA.groupes || {};   /* pseudo-verbe → liste de verbes, ex. {deponents:[…]} */
function verbMatch(v){ const g=GRP[SET.verbe]; return g ? g.indexOf(v)>=0 : v===SET.verbe; }

/* ---- réglages & records persistés (localStorage, 100 % local) ---- */
const SET_KEY = "verbes.settings.v1", META_KEY = "verbes.meta.v1";
function readJSON(k){ try{ return JSON.parse(localStorage.getItem(k)||"{}")||{}; }catch(e){ return {}; } }
let SET  = Object.assign({sound:true, theme:"auto", verbe:"tous", temps:"reg", voix:"tous", mode:"memoire"}, readJSON(SET_KEY));
let META = Object.assign({bestStreak:0}, readJSON(META_KEY));
const CARTES = DATA.cartes || [];   /* mode Mémoire : lemme → formes principales + sens */
function saveSet(){ try{ localStorage.setItem(SET_KEY, JSON.stringify(SET)); }catch(e){} }
function saveMeta(){ try{ localStorage.setItem(META_KEY, JSON.stringify(META)); }catch(e){} }
function applyTheme(){
  const t = (SET.theme==="light"||SET.theme==="dark") ? SET.theme : null;
  if(t) document.documentElement.setAttribute("data-theme", t);
  else  document.documentElement.removeAttribute("data-theme");
}

const COUNTS = [10,20,30];
const T_OPTS = [["reg","Réguliers (indicatif, subjonctif, impératif, infinitif)"],
                ["tous","Tous (avec participes et supins)"]];
const X_OPTS = [["actif","Actif"], ["passif","Passif"], ["tous","Les deux"]];

/* ---- utilitaires ---- */
function shuffle(a){ for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];} return a; }
function matchA(a){
  if(SET.temps!=="tous" && a.c!=="reg") return false;
  if(SET.voix==="actif"  && a.x!=="act") return false;
  if(SET.voix==="passif" && a.x!=="pas") return false;
  return true;
}
function scopeEntries(){ return SET.verbe==="tous" ? ENTREE : ENTREE.filter(function(e){ return e.a.some(function(an){ return verbMatch(an.v); }); }); }
function matchEntries(){ return scopeEntries().filter(function(e){ return e.a.some(matchA); }); }
function correctTrads(e){ const s=new Set(),out=[]; for(const a of e.a){ if(matchA(a)&&a.t&&!s.has(a.t)){ s.add(a.t); out.push(a.t);} } return out; }
function ownTrads(e){ const s=new Set(); for(const a of e.a){ if(a.t) s.add(a.t); } return s; }
function verbsOf(e){ const s=new Set(); for(const a of e.a) s.add(a.v); return [...s].join(" · "); }

/* ---- progression adaptative (localStorage, 100% local) ---- */
/* La clé d'une forme est sa forme canonique (variante « x / y » incluse). */
const STORE_KEY = "verbes.progress.v1";
/* Progression SÉPARÉE par mode : reconnaître une forme (QCM) et restituer les
   formes principales de mémoire (Mémoire) sont deux compétences distinctes. */
const MEMO_STORE_KEY = "verbes.progress.memo.v1";
function storeKey(){ return SET.mode==="memoire" ? MEMO_STORE_KEY : STORE_KEY; }
function loadStats(){ try{ return JSON.parse(localStorage.getItem(storeKey())||"{}")||{}; }catch(e){ return {}; } }
let STATS = loadStats();
function saveStats(){ try{ localStorage.setItem(storeKey(), JSON.stringify(STATS)); }catch(e){} }
function wordId(e){ return e.f; }
/* Poids d'une forme : ×2 à chaque erreur (jusqu'à 32, soit bien plus souvent),
   ÷2 à chaque réussite (jusqu'à 0.1, soit jusqu'à 10× MOINS souvent qu'une
   forme jamais rencontrée). Une forme bien acquise se fait donc rare. */
const W_MIN = 0.1, W_MAX = 32;
function weightOf(e){ const s=STATS[wordId(e)]; if(!s||typeof s.w!=="number") return 1; return Math.min(Math.max(s.w,W_MIN),W_MAX); }
function recordAnswer(e, ok){ const id=wordId(e); const s=STATS[id]||(STATS[id]={w:1,c:0,e:0});
  if(ok){ s.w=Math.max(W_MIN,(s.w||1)/2); s.c=(s.c||0)+1; } else { s.w=Math.min(W_MAX,(s.w||1)*2); s.e=(s.e||1); }
  s.t=Date.now(); saveStats(); }
function trackedCount(){ return Object.keys(STATS).length; }
function weakCount(){ let n=0; for(const id in STATS){ if((STATS[id].w||1)>=4) n++; } return n; }
function masteredCount(){ let n=0; for(const id in STATS){ if((STATS[id].w||1)<=0.25) n++; } return n; }
function weakEntries(){ return matchEntries().filter(function(e){ return weightOf(e)>=4; }); }
function updateWeakBtn(){ const b=document.getElementById("reviseWeak"); if(!b) return;
  if(isMemo()){
    const n=weakCards().length;
    b.classList.toggle("hidden", n===0);
    if(n) b.textContent=`🎯 Réviser mes ${n} verbe(s) fragile(s)`;
    return;
  }
  const n=weakEntries().length;
  b.classList.toggle("hidden", n===0);
  if(n) b.textContent=`🎯 Réviser mes ${n} forme(s) fragile(s)`;
}
function resetProgress(){ STATS={}; saveStats();
  /* les deux modes ayant une progression séparée, on efface aussi celle de l'autre */
  try{ localStorage.removeItem(SET.mode==="memoire"?STORE_KEY:MEMO_STORE_KEY); }catch(e){}
  updateProgStatus(); updateWeakBtn(); }

/* tirage SANS doublon, pondéré par weightOf → les formes ratées sortent davantage */
function weightedSample(items, k, wt){
  const pool=items.slice(), out=[];
  while(out.length<k && pool.length){
    let total=0; for(const it of pool) total+=wt(it);
    let pick=pool.length-1;
    if(total>0){ let r=Math.random()*total; for(let i=0;i<pool.length;i++){ r-=wt(pool[i]); if(r<=0){ pick=i; break; } } }
    else { pick=Math.floor(Math.random()*pool.length); }
    out.push(pool[pick]); pool.splice(pick,1);
  }
  return out;
}

/* ---- mode Mémoire : une carte = un verbe (lemme minimal → fiche complète) ----
   Les cartes viennent de build_memo() (formes principales des CONJUGATIONS). */
function cardW(c){ const s=STATS["card|"+c.v]; if(!s||typeof s.w!=="number") return 1;
  return Math.min(Math.max(s.w,W_MIN),W_MAX); }
function cardPool(){ return SET.verbe==="tous" ? CARTES.slice() : CARTES.filter(function(c){ return verbMatch(c.v); }); }
function recordMemo(c,v){ const id="card|"+c.v; const s=STATS[id]||(STATS[id]={w:1,c:0,e:0});
  if(v==="ok"){ s.w=Math.max(W_MIN,(s.w||1)/4); s.c=(s.c||0)+1; }
  else if(v==="ko"){ s.w=Math.min(W_MAX,(s.w||1)*2); s.e=(s.e||0)+1; }
  s.t=Date.now(); saveStats(); }
function weakCards(){ return cardPool().filter(function(c){ return cardW(c)>=4; }); }
/* Les 10 verbes sont peu nombreux → le deck peut répéter une carte pour
   atteindre le nombre choisi, jamais deux fois de suite. */
function makeCardDeck(cfg){
  const pool=cardPool();
  if(!pool.length) return [];
  const adaptive = cfg.adaptive && trackedCount()>0;
  const out=[];
  while(out.length<cfg.count){
    const batch = adaptive ? weightedSample(pool, pool.length, cardW) : shuffle(pool.slice());
    if(!batch.length) break;
    if(out.length && batch.length>1 && batch[0].v===out[out.length-1].v) batch.push(batch.shift());
    for(const c of batch){ if(out.length<cfg.count) out.push(c); }
  }
  return out;
}

/* ---- construction de l'écran config ---- */
const verbList=document.getElementById("verbList");
const tempsList=document.getElementById("tempsList");
const voixList=document.getElementById("voixList");
const countList=document.getElementById("countList");

function radios(box, name, opts, cur, onpick){
  box.innerHTML="";
  for(const o of opts){
    const id=name+"_"+String(o[0]).replace(/[^A-Za-z0-9]/g,"_"), d=document.createElement("div"); d.className="chk";
    d.innerHTML=`<input type="radio" name="${name}" id="${id}" value="${o[0]}" ${o[0]===cur?"checked":""}><label for="${id}">${o[1]}</label>`;
    box.appendChild(d);
  }
  box.addEventListener("change",function(){
    const sel=box.querySelector(`input[name="${name}"]:checked`);
    if(sel){ onpick(sel.value); }
  });
}
radios(verbList,"verbe", VERBES.map(v=>[v,v]).concat([["deponents","⭐ Les 5 déponents"],["tous","Tous les verbes"]]), SET.verbe,
       function(v){ SET.verbe=v; saveSet(); updateSubtitle(); updateWeakBtn(); });
radios(tempsList,"temps", T_OPTS, SET.temps,
       function(v){ SET.temps=v; saveSet(); updateSubtitle(); updateWeakBtn(); });
radios(voixList,"voix", X_OPTS, SET.voix,
       function(v){ SET.voix=v; saveSet(); updateSubtitle(); updateWeakBtn(); });
/* sélecteur de mode : QCM (reconnaissance) ou Mémoire (rappel actif).
   Défaut : Mémoire — l'élève reformule les formes principales, puis s'auto-évalue. */
const modeList=document.getElementById("modeList");
if(SET.mode!=="qcm" && SET.mode!=="memoire") SET.mode="memoire";
radios(modeList,"mode", [["qcm","❓ QCM"],["memoire","🧠 Mémoire"]], SET.mode,
       function(v){ SET.mode=v; saveSet();
         STATS=loadStats();                 // chaque mode a sa propre progression
         updateProgStatus(); updateWeakBtn(); updateModeHints(); });
function isMemo(){ return SET.mode==="memoire"; }
function updateModeHints(){
  const mh=document.getElementById("modeHint");
  if(mh) mh.textContent = isMemo()
    ? "L'app affiche le verbe au minimum (ex. « Amo »). Tu reformules les 5 formes principales et le sens dans ta tête, le décompte de 5 s passe, la fiche complète s'affiche — tu te notes."
    : "L'app affiche une forme latine complète, tu reconnais tous ses équivalents français.";
  const ah=document.getElementById("adaptHint");
  if(ah) ah.textContent = isMemo()
    ? "« Acquis » divise la fréquence d'un verbe par 4, « Non acquis » la double — « Revoir » ne change rien."
    : "Chaque erreur double la fréquence d'une forme, chaque réussite la divise par deux — jusqu'à 10× moins souvent pour une forme bien acquise.";
  /* les filtres « temps » et « voix » ne concernent que le QCM */
  const ft=document.getElementById("fsTemps"), fv=document.getElementById("fsVoix");
  if(ft) ft.classList.toggle("hidden", isMemo());
  if(fv) fv.classList.toggle("hidden", isMemo());
}
for(const c of COUNTS){
  const id="count_"+c;
  const d=document.createElement("div"); d.className="chk";
  d.innerHTML=`<input type="radio" name="count" id="${id}" value="${c}" ${c===20?"checked":""}><label for="${id}">${c}</label>`;
  countList.appendChild(d);
}
function updateSubtitle(){
  const n=matchEntries().length;
  const v = SET.verbe==="tous" ? "tous les verbes"
        : SET.verbe==="deponents" ? "les 5 déponents" : SET.verbe.toLowerCase();
  const t = T_OPTS.find(o=>o[0]===SET.temps)[1].split(" (")[0].toLowerCase();
  const x = X_OPTS.find(o=>o[0]===SET.voix)[1].toLowerCase();
  document.getElementById("subtitle").textContent =
    `${n} formes · ${v} · temps ${t} · voix ${x}`;
}

/* réglages : son + thème */
const soundBox=document.getElementById("sound");
soundBox.checked=!!SET.sound;
soundBox.onchange=function(){ SET.sound=soundBox.checked; saveSet(); if(SET.sound) beep(true); };
[].forEach.call(document.querySelectorAll('input[name="theme"]'), function(i){
  if(i.value===SET.theme) i.checked=true;
  i.onchange=function(){ SET.theme=i.value; saveSet(); applyTheme(); };
});
function initConfig(){ applyTheme(); updateSubtitle(); updateWeakBtn(); updateModeHints(); }

/* ---- sélection courante ---- */
function readConfig(){
  const count=+(document.querySelector('input[name="count"]:checked')||{}).value||20;
  const adaptive=document.getElementById("adaptive").checked;
  return {count,adaptive};
}
/* déduplique (forme canonique) pour éviter les répétitions exactes */
function dedupe(list){
  const seen=new Set(), out=[];
  for(const e of shuffle(list.slice())){ const k=wordId(e); if(!seen.has(k)){ seen.add(k); out.push(e); } }
  return out;
}
/* variante d'affichage tirée au hasard parmi « x / y », sans collision avec
   les autres formes affichées dans la même session (comme les fiches PDF) */
function assignDisplays(deck){
  const used=new Set();
  for(const e of deck){
    const cands=e.vs.filter(function(v){ return !used.has(v); });
    const pool=cands.length?cands:e.vs;
    e._disp=pool[Math.floor(Math.random()*pool.length)];
    used.add(e._disp);
  }
  return deck;
}
function makeDeck(cfg){
  const uniq=dedupe(matchEntries());
  const deck = (cfg.adaptive && trackedCount()>0)
    ? weightedSample(uniq, cfg.count, weightOf)   /* privilégie les formes ratées */
    : shuffle(uniq).slice(0, cfg.count);
  return assignDisplays(deck);
}
function makeOptions(e){
  const correct=correctTrads(e);
  /* distracteurs : équivalents français d'AUTRES formes du périmètre courant */
  const own=ownTrads(e), seen=new Set(correct), dist=[];
  for(const x of matchEntries()){
    if(x===e) continue;
    for(const a of x.a){ if(matchA(a)&&a.t&&!seen.has(a.t)&&!own.has(a.t)){ seen.add(a.t); dist.push(a.t);} }
  }
  shuffle(dist);
  const extra = correct.length<=1 ? 3 : correct.length<=3 ? 2 : 1;
  const opts=shuffle(correct.concat(dist.slice(0,extra)));
  return {opts, correct:new Set(correct)};
}

/* ---- machine à états du quiz ---- */
const screens={config:document.getElementById("screen-config"),quiz:document.getElementById("screen-quiz"),score:document.getElementById("screen-score")};
function show(name){ for(const k in screens) screens[k].classList.toggle("hidden", k!==name); window.scrollTo(0,0); }
/* minuteur unique, annulable et « flushable » (le tap peut sauter l'attente) */
let curTimer=null, pendingFn=null;
function unschedule(){ if(curTimer){ clearTimeout(curTimer); curTimer=null; } pendingFn=null; }
function schedule(fn,ms){ unschedule(); pendingFn=fn; curTimer=setTimeout(function(){ curTimer=null; pendingFn=null; fn(); }, ms); }
function flush(){ const f=pendingFn; unschedule(); if(f) f(); }

let deck=[], idx=0, score=0, locked=false, phase="idle"; // idle | think | count | answer | reveal
let misses=[], streak=0, sessionBest=0;
let memoMisses=[], nWarn=0, nKo=0, memoTimer=null, countStartedAt=0;
let curCorrect=new Set();
function setHint(t){ const el=document.getElementById("tapHint"); if(el) el.textContent=t||""; }

/* ---- petit son généré à la volée (aucun fichier, fonctionne hors-ligne) ---- */
let AC=null;
function beep(ok){
  if(!SET.sound) return;
  try{
    AC = AC || new (window.AudioContext||window.webkitAudioContext)();
    if(AC.state==="suspended") AC.resume();
    const t=AC.currentTime, o=AC.createOscillator(), g=AC.createGain();
    o.connect(g); g.connect(AC.destination); o.type="sine";
    if(ok){ o.frequency.setValueAtTime(620,t); o.frequency.exponentialRampToValueAtTime(950,t+0.12); }
    else  { o.frequency.setValueAtTime(300,t);  o.frequency.exponentialRampToValueAtTime(150,t+0.20); }
    g.gain.setValueAtTime(0.0001,t);
    g.gain.exponentialRampToValueAtTime(0.16,t+0.02);
    g.gain.exponentialRampToValueAtTime(0.0001,t+0.30);
    o.start(t); o.stop(t+0.32);
  }catch(e){}
}
function updateStreak(){ const el=document.getElementById("qStreak"); if(el) el.textContent = streak>=2 ? "🔥 "+streak : ""; }

/* ---- démarrage d'une session (depuis la config ou depuis une liste de formes) ---- */
function beginDeck(list, warn){
  if(!list || list.length===0){
    if(warn) warn.textContent="⚠️ Aucune forme : change de verbe, de temps ou de voix.";
    else { const w=document.getElementById("configWarn"); if(w) w.textContent="⚠️ Aucune forme pour cette sélection."; }
    return false;
  }
  deck=list; idx=0; score=0; misses=[]; memoMisses=[]; nWarn=0; nKo=0; streak=0; sessionBest=0;
  updateStreak();
  const cw=document.getElementById("configWarn"); if(cw) cw.textContent="";
  show("quiz"); nextPrompt(); return true;
}
function nextPrompt(){ if(isMemo()) askCard(); else askQuestion(); }
function startQuiz(){
  const cfg=readConfig(), warn=document.getElementById("configWarn");
  warn.textContent="";
  beginDeck(isMemo()?makeCardDeck(cfg):makeDeck(cfg), warn);
}
/* Réviser uniquement les formes ratées de la session qui vient de finir */
document.getElementById("reviseBtn").onclick=function(ev){
  ev.stopPropagation();
  if(isMemo()){ if(memoMisses.length) beginDeck(memoMisses); }
  else if(misses.length) beginDeck(dedupe(misses));
};
/* Réviser les formes fragiles mémorisées (poids élevé, toutes sessions confondues) */
document.getElementById("reviseWeak").onclick=function(ev){
  ev.stopPropagation();
  const warn=document.getElementById("configWarn");
  const w=isMemo()?weakCards():dedupe(weakEntries());
  if(!w.length){ warn.textContent="⚠️ Aucune forme fragile pour l'instant : entraîne-toi un peu !"; return; }
  beginDeck(w, warn);
};
function askQuestion(){
  unschedule(); locked=false; phase="think";
  const e=deck[idx];
  document.getElementById("qCount").textContent=`Question ${idx+1} / ${deck.length}`;
  document.getElementById("qType").textContent=verbsOf(e);
  document.getElementById("progBar").style.width=(100*idx/deck.length)+"%";
  document.getElementById("qPos").textContent="Forme latine";
  document.getElementById("qLatin").textContent=e._disp||e.f;
  const fb=document.getElementById("feedback"); fb.textContent=""; fb.className="feedback";
  const optsBox=document.getElementById("opts"); optsBox.classList.add("hidden"); optsBox.classList.remove("locked"); optsBox.innerHTML="";
  document.getElementById("validBtn").classList.add("hidden");
  document.getElementById("memoCount").classList.add("hidden");
  document.getElementById("memoReveal").classList.add("hidden");
  document.getElementById("memoBtns").classList.add("hidden");
  document.getElementById("think").classList.remove("hidden");
  setHint("👆 Touche l'écran pour afficher les réponses");

  const {opts,correct}=makeOptions(e); curCorrect=correct;
  const reveal=function(){
    if(phase!=="think") return;
    phase="answer";
    document.getElementById("think").classList.add("hidden");
    optsBox.classList.remove("hidden");
    for(const txt of opts){
      const b=document.createElement("button"); b.type="button"; b.className="opt"; b.textContent=txt;
      b.onclick=function(ev){
        ev.stopPropagation();
        if(locked || phase!=="answer") return;
        b.classList.toggle("sel");
        updateValidBtn();
      };
      optsBox.appendChild(b);
    }
    setHint("👉 Sélectionne TOUS les équivalents français, puis « Valider »");
  };
  schedule(reveal, 3000); // révélation après 3 s — SAUTABLE par un tap
}
function updateValidBtn(){
  const anySel=!!document.querySelector("#opts .opt.sel");
  document.getElementById("validBtn").classList.toggle("hidden", !anySel || phase!=="answer");
}
function validate(){
  if(locked || phase!=="answer") return;
  const btns=[...document.getElementById("opts").querySelectorAll(".opt")];
  const chosen=btns.filter(b=>b.classList.contains("sel")).map(b=>b.textContent);
  if(!chosen.length) return;
  locked=true; phase="reveal";
  const ok = chosen.length===curCorrect.size && chosen.every(function(t){ return curCorrect.has(t); });
  const entry=deck[idx];
  recordAnswer(entry, ok); // alimente l'entraînement adaptatif
  for(const b of btns){
    const inC=curCorrect.has(b.textContent), sel=b.classList.contains("sel");
    if(inC && sel) b.classList.add("ok");
    else if(sel && !inC) b.classList.add("ko");
    else if(inC && !sel){ b.classList.add("ko"); b.classList.add("miss"); }
    b.disabled=true;
  }
  const optsBox=document.getElementById("opts");
  optsBox.classList.add("locked"); // le tap traverse les réponses => passe à la suite
  document.getElementById("validBtn").classList.add("hidden");
  const fb=document.getElementById("feedback");
  let h = ok ? "✅ Toutes les bonnes réponses !"
             : "❌ Il fallait sélectionner : "+[...curCorrect].join(" · ");
  h += `<div class="ans">`+entry.a.filter(matchA).map(function(a){
         return `${a.t} <span class="anl">— ${a.v} · ${a.l}</span>`;
       }).join("<br/>")+`</div>`;
  fb.innerHTML=h; fb.className="feedback "+(ok?"good":"bad");
  if(ok){
    score++; streak++; if(streak>sessionBest) sessionBest=streak;
    if(streak>META.bestStreak){ META.bestStreak=streak; saveMeta(); }
  }else{
    streak=0;
    const id=wordId(entry);
    if(!misses.some(function(m){ return wordId(m)===id; })) misses.push(entry);
  }
  updateStreak();
  beep(ok);
  setHint("👆 Touche l'écran pour continuer");
  schedule(next, 3000); // 3 s d'affichage — SAUTABLE par un tap
}
/* ---- machine du mode Mémoire ----
   verbe minimal → décompte visible de 5 s (sautable par un tap) → révélation
   des formes principales + du sens → 3 boutons de verdict (auto-évaluation). */
function stopCount(){ if(memoTimer){ clearInterval(memoTimer); memoTimer=null; } }
function askCard(){
  unschedule(); stopCount(); locked=false; phase="count";
  const c=deck[idx];
  document.getElementById("qCount").textContent=`Carte ${idx+1} / ${deck.length}`;
  document.getElementById("qType").textContent=c.v;
  document.getElementById("progBar").style.width=(100*idx/deck.length)+"%";
  document.getElementById("qPos").textContent="Rappel actif";
  document.getElementById("qLatin").textContent=c.w;
  const fb=document.getElementById("feedback"); fb.textContent=""; fb.className="feedback";
  document.getElementById("think").classList.add("hidden");
  const optsBox=document.getElementById("opts"); optsBox.classList.add("hidden"); optsBox.classList.remove("locked"); optsBox.innerHTML="";
  document.getElementById("validBtn").classList.add("hidden");
  document.getElementById("memoReveal").classList.add("hidden"); document.getElementById("memoReveal").innerHTML="";
  document.getElementById("memoBtns").classList.add("hidden");
  document.getElementById("memoCount").classList.remove("hidden");
  setHint("👆 Touche pour révéler la réponse");
  countStartedAt=Date.now();   // protège le début du décompte des taps « continuer »
  startCount(5);
}
function startCount(sec){
  const num=document.getElementById("countNum"), bar=document.getElementById("countBar");
  let left=sec;
  const paint=function(){ num.textContent=left; bar.style.width=(100*left/sec)+"%"; };
  paint();
  memoTimer=setInterval(function(){
    left--;
    if(left<=0){ stopCount(); revealCard(); return; }
    paint();
  },1000);
}
function revealCard(){
  if(phase!=="count") return;
  stopCount(); phase="answer";
  document.getElementById("memoCount").classList.add("hidden");
  const c=deck[idx];
  /* les formes principales complètes, en grand ; le sens en dessous */
  document.getElementById("qLatin").textContent=c.pp;
  const box=document.getElementById("memoReveal"); box.innerHTML="";
  const row=document.createElement("div"); row.className="mrow";
  const la=document.createElement("span"); la.className="la"; la.textContent=c.v.toLowerCase();
  const fr=document.createElement("span"); fr.className="fr"; fr.textContent=c.trad;
  row.appendChild(la); row.appendChild(fr); box.appendChild(row);
  box.classList.remove("hidden");          // le sens doit être visible
  document.getElementById("memoBtns").classList.remove("hidden");
  setHint("");
}
function memoVerdict(v){
  if(locked || phase!=="answer") return; locked=true; phase="reveal";
  document.getElementById("memoBtns").classList.add("hidden");
  const c=deck[idx];
  recordMemo(c,v);   // alimente l'entraînement adaptatif du mode Mémoire
  const fb=document.getElementById("feedback");
  if(v==="ok"){
    score++; streak++; if(streak>sessionBest) sessionBest=streak;
    if(streak>META.bestStreak){ META.bestStreak=streak; saveMeta(); }
    fb.textContent="✅ Bien !"; fb.className="feedback good";
  }else if(v==="warn"){
    nWarn++;
    fb.textContent="👀 À revoir — le verbe garde sa fréquence habituelle."; fb.className="feedback";
  }else{
    nKo++; streak=0; memoMisses.push(c);
    fb.textContent="❌ Non acquis — le verbe reviendra plus souvent."; fb.className="feedback bad";
  }
  updateStreak();
  if(v==="ok") beep(true); else if(v==="ko") beep(false);
  setHint("👆 Touche l'écran pour continuer");
  schedule(next, 3000); // 3 s d'affichage — SAUTABLE par un tap
}
document.getElementById("mbtnOk").onclick=function(ev){ ev.stopPropagation(); memoVerdict("ok"); };
document.getElementById("mbtnWarn").onclick=function(ev){ ev.stopPropagation(); memoVerdict("warn"); };
document.getElementById("mbtnKo").onclick=function(ev){ ev.stopPropagation(); memoVerdict("ko"); };
function next(){ idx++; if(idx>=deck.length) finish(); else nextPrompt(); }
function finish(){
  unschedule(); stopCount(); phase="idle"; setHint("");
  document.getElementById("memoCount").classList.add("hidden");
  document.getElementById("memoBtns").classList.add("hidden");
  document.getElementById("progBar").style.width="100%";
  document.getElementById("scoreBig").textContent=`${score} / ${deck.length}`;
  const p=Math.round(100*score/deck.length);
  const msg=document.getElementById("scoreMsg");
  msg.textContent = p>=90 ? "🏆 Excellent ! Tu maîtrises." : p>=70 ? "👍 Bien joué ! Encore un effort." :
                      p>=50 ? "🙂 Pas mal — continue à t'entraîner." : "💪 Continue, tu vas progresser !";
  const st=document.getElementById("scoreStreak");
  if(st) st.textContent = isMemo()
    ? `✅ ${score} acquis · 🟠 ${nWarn} à revoir · ❌ ${nKo} non acquis` + (sessionBest>=2 ? ` · 🔥 série ${sessionBest}` : "")
    : (sessionBest>=2
      ? `🔥 Meilleure série de la session : ${sessionBest}` + (META.bestStreak>sessionBest ? ` · record : ${META.bestStreak}` : "")
      : "");
  // les formes ratées de la session, à revoir en un clic
  const ul=document.getElementById("missesList"),
        mt=document.getElementById("missesTitle"),
        rb=document.getElementById("reviseBtn");
  ul.innerHTML="";
  const list=isMemo()?memoMisses:misses;
  if(list.length){
    mt.classList.remove("hidden"); ul.classList.remove("hidden"); rb.classList.remove("hidden");
    for(const m of list.slice(0,20)){
      const li=document.createElement("li");
      const la=document.createElement("span"); la.className="la";
      const fr=document.createElement("span"); fr.className="fr";
      if(isMemo()){
        la.textContent=m.w;
        fr.textContent=`${m.pp} — ${m.trad}`;
      }else{
        la.textContent=m._disp||m.f;
        fr.textContent=[...ownTrads(m)].join(" · ");
      }
      li.appendChild(la); li.appendChild(fr); ul.appendChild(li);
    }
    if(list.length>20){
      const li=document.createElement("li"), fr=document.createElement("span");
      fr.className="fr"; fr.textContent=`… et ${list.length-20} autre(s)`;
      li.appendChild(fr); ul.appendChild(li);
    }
  }else{
    mt.classList.add("hidden"); ul.classList.add("hidden"); rb.classList.add("hidden");
  }
  updateWeakBtn();
  show("score");
}

document.getElementById("startBtn").onclick=function(ev){ ev.stopPropagation(); startQuiz(); };
document.getElementById("validBtn").onclick=function(ev){ ev.stopPropagation(); validate(); };
document.getElementById("againBtn").onclick=function(ev){ ev.stopPropagation(); unschedule(); phase="idle"; updateProgStatus(); updateWeakBtn(); show("config"); };

/* Tap = sauter l'attente : « think » → afficher les réponses ; « count » → révéler
   (jamais pendant les 700 ms qui suivent le départ du décompte : le tap qui fait
   passer à la carte suivante ne doit pas avaler le compte à rebours) ;
   « reveal » → question suivante */
document.addEventListener("click", function(){
  if(screens.quiz.classList.contains("hidden")) return;
  if(phase==="think" || phase==="reveal") flush();
  else if(phase==="count"){ if(Date.now()-countStartedAt<700) return; stopCount(); revealCard(); }
});
function updateProgStatus(){ const el=document.getElementById("progStatus"); if(!el) return; const t=trackedCount();
  if(isMemo()){
    el.textContent = "Mode Mémoire — " + (t===0 ? "aucun historique : les verbes sont tirés au hasard. Les verbes ratés seront privilégiés, les verbes réussis écartés."
      : `${t} verbe(s) suivi(s) · ${weakCount()} fragile(s) (proposé(s) plus souvent) · ${masteredCount()} bien acquis (proposé(s) moins souvent).`);
    return;
  }
  el.textContent = "Mode QCM — " + (t===0 ? "aucun historique : les questions sont tirées au hasard. Les formes ratées seront privilégiées, les formes réussies écartées."
    : `${t} forme(s) suivie(s) · ${weakCount()} fragile(s) (proposée(s) plus souvent) · ${masteredCount()} bien acquise(s) (proposée(s) moins souvent).`); }
document.getElementById("resetProg").onclick=()=>{ if(confirm("Effacer toute la progression ? Les formes ne seront plus privilégiées.")) resetProgress(); };
updateProgStatus();
initConfig();
/* clavier : 1-8 pour (dé)sélectionner une réponse, Entrée pour Valider ;
   en mode Mémoire : 1/2/3 = acquis / revoir / non acquis */
document.addEventListener("keydown",function(e){
  if(screens.quiz.classList.contains("hidden")) return;
  if(isMemo()){
    if(phase==="answer" && !locked){
      if(e.key==="1") memoVerdict("ok");
      else if(e.key==="2") memoVerdict("warn");
      else if(e.key==="3") memoVerdict("ko");
    }
    return;
  }
  if(locked||phase!=="answer") return;
  const btns=document.getElementById("opts").querySelectorAll(".opt");
  if(["1","2","3","4","5","6","7","8"].includes(e.key)){
    const b=btns[+e.key-1];
    if(b && !b.disabled){ b.classList.toggle("sel"); updateValidBtn(); }
  }else if(e.key==="Enter"){
    const vb=document.getElementById("validBtn");
    if(!vb.classList.contains("hidden")) validate();
  }
});
</script>
</body>
</html>
"""

if __name__ == "__main__":
    build()
