#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Génère l'application standalone « Vocabulaire latin — Forum 9e & 10e ».

Lit `dico_latin_forum9.json` et `dico_latin_forum10.json` (dans le même dossier)
et produit un fichier HTML autonome contenant TOUTES les données (aucune requête
réseau). L'app fonctionne hors-ligne, en double-clic sur le .html.

Usage :  python3 build_vocab_app.py [dossier]
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
# Dictionnaires à embarquer (le 10e est optionnel : ignoré s'il est absent)
SRCS = ["dico_latin_forum9.json", "dico_latin_forum10.json", "dico_latin_11_5.json",
        "dico_latin_11_6.json"]
OUT = "vocabulaire_9e-10e.html"

TEMPLATE = r"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">
<!-- iOS : comportement « app » plein écran + pas de détection d'appels -->
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="Latin 9e·10e">
<meta name="format-detection" content="telephone=no,address=no,email=no">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#eef2ff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0b1120" media="(prefers-color-scheme: dark)">
<title>Latin 9ᵉ, 10ᵉ &amp; 11.5-11.6 — Vocabulaire</title>
<script>
/* Applique le thème AVANT le premier rendu (évite le flash clair/sombre) */
try{ var _t=(JSON.parse(localStorage.getItem("vocab9e.settings.v1")||"{}")||{}).theme||"auto";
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
  header h1{margin:4px 0 2px;font-size:26px}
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
  .opts.locked .opt{pointer-events:none} /* pendant la révélation : le tap traverse et passe à la suite */
  .opt.ok{background:var(--okbg);border-color:var(--ok);color:var(--okink)}
  .opt.ko{background:var(--kobg);border-color:var(--ko);color:var(--koink)}
  /* série de bonnes réponses (streak) */
  .streak{color:var(--accent);font-weight:800;white-space:nowrap}
  /* écran résultat : mots à revoir */
  .missesTitle{text-align:left;font-weight:800;font-size:14px;margin:2px 0 8px}
  .misses{text-align:left;margin:0 0 6px;padding:0;list-style:none}
  .misses li{display:flex;justify-content:space-between;align-items:baseline;gap:12px;padding:10px 12px;
             border:1px solid var(--line);border-radius:12px;margin-bottom:8px;background:var(--field)}
  .misses .la{font-weight:800}
  .misses .fr{color:var(--muted);font-weight:600;text-align:right}
  .btn2{display:block;width:100%;margin-top:12px;padding:15px;font-size:17px;font-weight:800;color:var(--accent);
     background:var(--pill);border:1.5px solid var(--accent2);border-radius:14px;cursor:pointer}
  .btn2:active{transform:translateY(1px)}
  .feedback{text-align:center;font-weight:800;height:24px;margin-top:10px}
  .feedback.good{color:var(--ok)} .feedback.bad{color:var(--ko)}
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
    <div class="kicker">Vocabulaire latin</div>
    <h1>Forum 9ᵉ, 10ᵉ &amp; 11.5-11.6</h1>
    <p id="subtitle">Entraîne-toi sur les mots du manuel</p>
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
        <legend>🎓 Classe</legend>
        <div class="grid" id="classList"></div>
      </fieldset>

      <fieldset>
        <legend>📚 Choix du vocabulaire</legend>
        <div class="grid" id="vocList"></div>
        <div class="rowlinks">
          <button class="link-btn" id="allVoc" type="button">Tout cocher</button>
          <button class="link-btn" id="noneVoc" type="button">Tout décocher</button>
        </div>
      </fieldset>

      <fieldset>
        <legend>🏷️ Type de questions</legend>
        <div class="grid" id="typeList"></div>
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
        <div class="tiny" id="adaptHint" style="margin-left:0;margin-top:8px">Chaque erreur double la fréquence d'un mot, chaque réussite la divise par deux — jusqu'à 10× moins souvent pour un mot bien acquis.</div>
        <div class="tiny" id="progStatus" style="margin-top:8px"></div>
        <button class="btn2 hidden" id="reviseWeak" type="button">🎯 Réviser mes mots fragiles</button>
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
      <div class="missesTitle hidden" id="missesTitle">📝 Mots à revoir</div>
      <ul class="misses hidden" id="missesList"></ul>
      <button class="btn2 hidden" id="reviseBtn" type="button">🎯 Réviser ces mots</button>
      <button class="btn-start" id="againBtn" type="button">🔁 Recommencer</button>
    </div>
  </section>

  <footer>Application autonome — données Forum 9ᵉ, 10ᵉ, 11.5 &amp; 11.6 embarquées (fonctionne hors-ligne).</footer>
</div>

<script>
const VOCAB = __VOCAB_DATA__;
const ENTREE = VOCAB.entrees || [];

/* ---- réglages & records persistés (localStorage, 100 % local) ---- */
const SET_KEY = "vocab9e.settings.v3", META_KEY = "vocab9e.meta.v1";
function readJSON(k){ try{ return JSON.parse(localStorage.getItem(k)||"{}")||{}; }catch(e){ return {}; } }
let SET  = Object.assign({sound:true, theme:"auto", classe:"11.6", mode:"memoire"}, readJSON(SET_KEY));
let META = Object.assign({bestStreak:0}, readJSON(META_KEY));
function saveSet(){ try{ localStorage.setItem(SET_KEY, JSON.stringify(SET)); }catch(e){} }
function saveMeta(){ try{ localStorage.setItem(META_KEY, JSON.stringify(META)); }catch(e){} }
function applyTheme(){
  const t = (SET.theme==="light"||SET.theme==="dark") ? SET.theme : null;
  if(t) document.documentElement.setAttribute("data-theme", t);
  else  document.documentElement.removeAttribute("data-theme");
}

/* ---- classes de questions (dérivées des données) ---- */
/* Une classe distincte est créée pour chaque type ayant >= SEUIL exemples ;
   les types rares (peu d'exemples) sont regroupés dans "autres". */
const SEUIL = 20;
const PLURIEL = {nom:"noms", verbe:"verbes", adjectif:"adjectifs", adverbe:"adverbes",
                 nombre:"nombres", préposition:"prépositions", conjonction:"conjonctions",
                 interrogatif:"interrogatifs", locution:"locutions"};
const ORDRE = ["nom","verbe","adjectif","adverbe","nombre"]; // priorité d'affichage
const COUNTS = [10,20,30];
const CL_LABEL = {"9e":"9ᵉ", "10e":"10ᵉ", "11.5":"11.5", "11.6":"11.6"};
const CLASSES = (VOCAB.classes && VOCAB.classes.length)
  ? VOCAB.classes : [...new Set(ENTREE.map(function(e){ return e.annee||"?"; }))];

function anneeOf(e){ return e.annee||"?"; }
function scopeEntries(){ return SET.classe==="tous" ? ENTREE.slice() : ENTREE.filter(function(e){ return anneeOf(e)===SET.classe; }); }

function buildCats(cl){
  const rows = (cl==="tous") ? ENTREE : ENTREE.filter(function(e){ return anneeOf(e)===cl; });
  const counts={};
  for(const e of rows) counts[e.type]=(counts[e.type]||0)+1;
  const qualifie=Object.keys(counts).filter(t=>counts[t]>=SEUIL);
  const propres=ORDRE.filter(t=>qualifie.includes(t))
                     .concat(qualifie.filter(t=>!ORDRE.includes(t)));
  const propresSet=new Set(propres);
  const cats=propres.map(function(t){ return {
    key:t, label:(PLURIEL[t]||t+"s"), count:counts[t],
    match:function(tt){ return function(e){ return e.type===tt; }; }(t)
  };});
  const nAutres=Object.keys(counts).filter(t=>!propresSet.has(t))
                               .reduce(function(s,t){ return s+counts[t]; },0);
  if(nAutres>0) cats.push({ key:"autres", label:"Autres", count:nAutres,
    match:function(e){ return !propresSet.has(e.type); } });
  cats.push({ key:"tous", label:"Tous", count:rows.length, match:function(){ return true; } });
  return cats;
}
let CATS = buildCats(SET.classe);
function catByKey(k){ return CATS.find(function(c){return c.key===k;}) || CATS[CATS.length-1]; }

/* ---- utilitaires ---- */
function shuffle(a){ for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];} return a; }
function distinctTrads(list){ const seen=new Set(),out=[]; for(const e of list){const t=(e.traduction_fr||"").trim(); if(t && !seen.has(t)){seen.add(t);out.push(t);} } return out; }

/* ---- construction de l'écran config ---- */
const vocList=document.getElementById("vocList");
const typeList=document.getElementById("typeList");
const classList=document.getElementById("classList");

/* Les cases « vocabulaire » dépendent de la classe choisie ; leur valeur encode
   « annee|numero » pour que les numéros de 9e et de 10e ne se mélangent pas. */
function renderVocList(){
  const map=new Map();
  for(const e of scopeEntries()){
    const vs=Array.isArray(e.vocabulaire)?e.vocabulaire:[e.vocabulaire];
    for(const v of vs){
      const k=anneeOf(e)+"|"+v;
      if(!map.has(k)) map.set(k, (SET.classe==="tous" ? (CL_LABEL[anneeOf(e)]||anneeOf(e))+" · " : "")+"Vocab. "+v);
    }
  }
  const keys=[...map.keys()].sort(function(a,b){
    const pa=a.split("|"), pb=b.split("|");
    return (CLASSES.indexOf(pa[0])-CLASSES.indexOf(pb[0])) || (+pa[1]-+pb[1]);
  });
  vocList.innerHTML="";
  for(const k of keys){
    const id="voc_"+k.replace(/[^A-Za-z0-9]/g,"_");
    const d=document.createElement("div"); d.className="chk";
    d.innerHTML=`<input type="checkbox" id="${id}" value="${k}" checked><label for="${id}">${map.get(k)}</label>`;
    vocList.appendChild(d);
  }
}
function renderTypeList(){
  typeList.innerHTML="";
  for(const c of CATS){
    const id="type_"+c.key;
    const d=document.createElement("div"); d.className="chk";
    // sélection MULTIPLE : toutes les cases cochées par défaut (« tous » = tout)
    d.innerHTML=`<input type="checkbox" name="type" id="${id}" value="${c.key}" checked><label for="${id}">${c.label}<span class="tiny">${c.count}</span></label>`;
    typeList.appendChild(d);
  }
  // « Tous » pilote les autres cases (sélection multiple)
  const all=document.getElementById("type_tous");
  const ones=[].slice.call(typeList.querySelectorAll('input[name="type"]')).filter(function(i){return i.value!=="tous";});
  if(all){
    all.addEventListener("change",function(){ ones.forEach(function(i){ i.checked=all.checked; }); });
    ones.forEach(function(i){ i.addEventListener("change",function(){ all.checked=ones.every(function(x){return x.checked;}); }); });
  }
}
function updateSubtitle(){
  const n=scopeEntries().length;
  const cl = SET.classe==="tous" ? CLASSES.map(function(c){ return CL_LABEL[c]||c; }).join(" + ")
                                 : (CL_LABEL[SET.classe]||SET.classe);
  document.getElementById("subtitle").textContent =
    `${n} mots · classe ${cl} · ${CATS.length-1} classes grammaticales`;
}

/* sélecteur de classe (une option par classe présente dans les données) */
(function(){
  const opts=CLASSES.map(function(c){ return [c, CL_LABEL[c]||c]; });
  if(CLASSES.length>1) opts.push(["tous", CLASSES.length===2 ? "Les deux" : "Toutes les classes"]);
  if(!opts.some(function(o){ return o[0]===SET.classe; })) SET.classe=opts[0][0];
  for(const o of opts){
    const id="class_"+o[0], d=document.createElement("div"); d.className="chk";
    d.innerHTML=`<input type="radio" name="classe" id="${id}" value="${o[0]}" ${o[0]===SET.classe?"checked":""}><label for="${id}">${o[1]}</label>`;
    classList.appendChild(d);
  }
  classList.addEventListener("change",function(){
    const sel=classList.querySelector('input[name="classe"]:checked');
    if(sel){ SET.classe=sel.value; saveSet(); }
    CATS = buildCats(SET.classe);
    renderVocList(); renderTypeList(); updateSubtitle(); updateWeakBtn();
  });
})();

/* sélecteur de mode : QCM (reconnaissance) ou Mémoire (rappel actif).
   Défaut : Mémoire — l'élève se rappelle l'info complète, puis s'auto-évalue. */
const modeList=document.getElementById("modeList");
if(SET.mode!=="qcm" && SET.mode!=="memoire") SET.mode="memoire";
(function(){
  for(const o of [["qcm","❓ QCM"],["memoire","🧠 Mémoire"]]){
    const id="mode_"+o[0], d=document.createElement("div"); d.className="chk";
    d.innerHTML=`<input type="radio" name="mode" id="${id}" value="${o[0]}" ${o[0]===SET.mode?"checked":""}><label for="${id}">${o[1]}</label>`;
    modeList.appendChild(d);
  }
  modeList.addEventListener("change",function(){
    const sel=modeList.querySelector('input[name="mode"]:checked');
    if(!sel) return;
    SET.mode=sel.value; saveSet();
    STATS=loadStats();               // chaque mode a sa propre progression
    updateProgStatus(); updateWeakBtn(); updateModeHints();
  });
})();
function isMemo(){ return SET.mode==="memoire"; }
function updateModeHints(){
  const mh=document.getElementById("modeHint");
  if(mh) mh.textContent = isMemo()
    ? "L'app affiche le mot au minimum (ex. « Consul »). Tu reformules tout dans ta tête, le décompte de 5 s passe, la fiche complète s'affiche — tu te notes."
    : "L'app affiche le mot complet, tu reconnais la bonne traduction parmi quatre.";
  const ah=document.getElementById("adaptHint");
  if(ah) ah.textContent = isMemo()
    ? "« Acquis » divise la fréquence d'un mot par 4, « Non acquis » la double — « Revoir » ne change rien."
    : "Chaque erreur double la fréquence d'un mot, chaque réussite la divise par deux — jusqu'à 10× moins souvent pour un mot bien acquis.";
}

const countList=document.getElementById("countList");
for(const c of COUNTS){
  const id="count_"+c;
  const d=document.createElement("div"); d.className="chk";
  d.innerHTML=`<input type="radio" name="count" id="${id}" value="${c}" ${c===20?"checked":""}><label for="${id}">${c}</label>`;
  countList.appendChild(d);
}
document.getElementById("allVoc").onclick=()=>document.querySelectorAll("#vocList input").forEach(i=>i.checked=true);
document.getElementById("noneVoc").onclick=()=>document.querySelectorAll("#vocList input").forEach(i=>i.checked=false);

/* réglages : son + thème */
const soundBox=document.getElementById("sound");
soundBox.checked=!!SET.sound;
soundBox.onchange=function(){ SET.sound=soundBox.checked; saveSet(); if(SET.sound) beep(true); };
[].forEach.call(document.querySelectorAll('input[name="theme"]'), function(i){
  if(i.value===SET.theme) i.checked=true;
  i.onchange=function(){ SET.theme=i.value; saveSet(); applyTheme(); };
});
function initConfig(){ applyTheme(); renderVocList(); renderTypeList(); updateSubtitle(); updateWeakBtn(); updateModeHints(); }

/* ---- progression adaptative (localStorage, 100% local) ---- */
/* v2 : la clé d'un mot inclut désormais l'année (un même mot en 9e et en 10e
       reste suivi séparément). */
const STORE_KEY = "vocab9e.progress.v2";
/* Progression SÉPARÉE par mode : reconnaître une traduction (QCM) et restituer
   la fiche complète de mémoire (Mémoire) sont deux compétences distinctes. */
const MEMO_STORE_KEY = "vocab9e.progress.memo.v1";
function storeKey(){ return SET.mode==="memoire" ? MEMO_STORE_KEY : STORE_KEY; }
function loadStats(){ try{ return JSON.parse(localStorage.getItem(storeKey())||"{}")||{}; }catch(e){ return {}; } }
let STATS = loadStats();
function saveStats(){ try{ localStorage.setItem(storeKey(), JSON.stringify(STATS)); }catch(e){} }
function wordId(e){ return anneeOf(e)+"|"+(e.lemme||e.forme||"")+"|"+(e.traduction_fr||""); }
/* Poids d'un mot : ×2 à chaque erreur (jusqu'à 32, soit bien plus souvent),
   ÷2 à chaque réussite (jusqu'à 0.1, soit jusqu'à 10× MOINS souvent qu'un mot
   jamais rencontré). Un mot bien acquis se fait donc rare sans disparaître. */
const W_MIN = 0.1, W_MAX = 32;
function weightOf(e){ const s=STATS[wordId(e)]; if(!s||typeof s.w!=="number") return 1; return Math.min(Math.max(s.w,W_MIN),W_MAX); }
function recordAnswer(e, ok){ const id=wordId(e); const s=STATS[id]||(STATS[id]={w:1,c:0,e:0});
  if(ok){ s.w=Math.max(W_MIN,(s.w||1)/2); s.c=(s.c||0)+1; } else { s.w=Math.min(W_MAX,(s.w||1)*2); s.e=(s.e||0)+1; }
  s.t=Date.now(); saveStats(); }
function trackedCount(){ return Object.keys(STATS).length; }
function weakCount(){ let n=0; for(const id in STATS){ if((STATS[id].w||1)>=4) n++; } return n; }
function masteredCount(){ let n=0; for(const id in STATS){ if((STATS[id].w||1)<=0.25) n++; } return n; }
function weakEntries(){ return scopeEntries().filter(function(e){ return weightOf(e)>=4; }); }
function updateWeakBtn(){ const b=document.getElementById("reviseWeak"); if(!b) return;
  const n=isMemo()?weakCards().length:weakEntries().length;
  b.classList.toggle("hidden", n===0);
  if(n) b.textContent=`🎯 Réviser mes ${n} mot(s) fragile(s)`;
}
function resetProgress(){ STATS={}; saveStats();
  /* les deux modes ayant une progression séparée, on efface aussi celle de l'autre */
  try{ localStorage.removeItem(SET.mode==="memoire"?STORE_KEY:MEMO_STORE_KEY); }catch(e){}
  updateProgStatus(); updateWeakBtn(); }

/* tirage SANS doublon, pondéré par weightOf → les mots ratés sortent davantage */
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

/* ---- mode Mémoire : une carte = un mot, regroupant toutes ses entrées ----
   (ex. « socius » adjectif + nom → une seule carte, toutes les traductions) */
function displayWord(e){
  let w=(e.lemme||e.forme||"").trim();
  if(/^[a-zà-öø-ÿ]/.test(w)) w=w.charAt(0).toUpperCase()+w.slice(1);
  return w;
}
function fullInfo(e){ return (e.forme||e.formes_principales||e.lemme||"").trim(); }
function lemmaKey(e){ return (e.lemme||e.forme||"").trim().toLowerCase(); }
function buildCards(list){
  const map=new Map();
  for(const e of list){
    const k=anneeOf(e)+"|"+lemmaKey(e);
    let c=map.get(k);
    if(!c){ c={w:displayWord(e), es:[], items:[]}; map.set(k,c); }
    c.es.push(e);
  }
  /* la révélation montre TOUTES les traductions du mot : on agrège toutes les
     entrées du dictionnaire qui partagent le même lemme (toutes catégories,
     tous vocabulaires, 9e et 10e), même si la sélection courante les exclut */
  for(const c of map.values()){
    const key=lemmaKey(c.es[0]);
    for(const e of ENTREE){
      if(lemmaKey(e)!==key) continue;
      const ik=fullInfo(e)+"|"+(e.traduction_fr||"");
      if(!c.items.some(function(it){ return it.k===ik; }))
        c.items.push({k:ik, la:fullInfo(e), fr:e.traduction_fr||"", ty:e.type||""});
    }
  }
  return [...map.values()];
}
function cardWeight(c){ let w=1; for(const e of c.es){ const x=weightOf(e); if(x>w) w=x; } return w; }
function makeCardDeck(cfg){
  const cards=buildCards(filterPool(cfg));
  if(cfg.adaptive && trackedCount()>0){
    return weightedSample(cards, cfg.count, cardWeight);   // privilégie les cartes ratées
  }
  return shuffle(cards).slice(0, cfg.count);
}
function weakCards(){ return buildCards(scopeEntries()).filter(function(c){ return cardWeight(c)>=4; }); }
/* Verdicts auto-évalués (renforcement du mode Mémoire) :
   acquis → poids ÷4 (le mot s'efface vite), revoir → inchangé, non acquis → ×2. */
function recordMemo(card,v){
  for(const e of card.es){
    const id=wordId(e); const s=STATS[id]||(STATS[id]={w:1,c:0,e:0});
    if(v==="ok"){ s.w=Math.max(W_MIN,(s.w||1)/4); s.c=(s.c||0)+1; }
    else if(v==="ko"){ s.w=Math.min(W_MAX,(s.w||1)*2); s.e=(s.e||0)+1; }
    s.t=Date.now();
  }
  saveStats();
}

/* ---- sélection courante ---- */
function readConfig(){
  const vols=[...document.querySelectorAll("#vocList input:checked")].map(i=>i.value); // "annee|numero"
  const typeKeys=[...document.querySelectorAll('#typeList input[name="type"]:checked')].map(i=>i.value).filter(v=>v!=="tous");
  const count=+(document.querySelector('input[name="count"]:checked')||{}).value||20;
  const adaptive=document.getElementById("adaptive").checked;
  return {vols,typeKeys,count,adaptive};
}
function filterPool(cfg){
  const cats=cfg.typeKeys.map(catByKey);
  return scopeEntries().filter(e=>{
    const vs=Array.isArray(e.vocabulaire)?e.vocabulaire:[e.vocabulaire];
    return vs.some(v=>cfg.vols.includes(anneeOf(e)+"|"+v)) && cats.some(c=>c.match(e));
  });
}
/* déduplique (année + mot + traduction) pour éviter les répétitions exactes */
function dedupe(list){
  const seen=new Set(), out=[];
  for(const e of shuffle(list.slice())){ const k=wordId(e); if(!seen.has(k)){ seen.add(k); out.push(e); } }
  return out;
}
function makeDeck(cfg){
  const uniq=dedupe(filterPool(cfg));
  if(cfg.adaptive && trackedCount()>0){
    // privilégie les mots déjà ratés (poids) ; sans doublon dans la session
    return weightedSample(uniq, cfg.count, weightOf);
  }
  return uniq.slice(0, cfg.count);
}
function makeOptions(entry){
  const correct=(entry.traduction_fr||"").trim();
  // distracteurs : même classe grammaticale dans la classe choisie, puis tout le lexique
  const near=scopeEntries();
  let dist = shuffle(distinctTrads(near.filter(e=>e.type===entry.type && e.traduction_fr!==correct)));
  if(dist.length<3){
    const extra=shuffle(distinctTrads(ENTREE.filter(e=>e.traduction_fr!==correct && !dist.includes(e.traduction_fr))));
    dist=dist.concat(extra);
  }
  const opts=shuffle([correct, ...dist.slice(0,3)]);
  return {opts, correct};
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

/* ---- démarrage d'une session (depuis la config ou depuis une liste de mots) ---- */
function beginDeck(list, warn){
  if(!list || list.length===0){
    if(warn) warn.textContent="⚠️ Aucun mot : change de classe, de vocabulaire ou de type.";
    else { const w=document.getElementById("configWarn"); if(w) w.textContent="⚠️ Aucun mot pour cette sélection."; }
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
  if(cfg.vols.length===0){ warn.textContent="⚠️ Choisis au moins un vocabulaire."; return; }
  if(cfg.typeKeys.length===0){ warn.textContent="⚠️ Choisis au moins un type de questions."; return; }
  warn.textContent="";
  beginDeck(isMemo()?makeCardDeck(cfg):makeDeck(cfg), warn);
}
/* Réviser uniquement les mots ratés de la session qui vient de finir */
document.getElementById("reviseBtn").onclick=function(ev){
  ev.stopPropagation();
  if(isMemo()){ if(memoMisses.length) beginDeck(memoMisses); }
  else if(misses.length) beginDeck(dedupe(misses));
};
/* Réviser les mots fragiles mémorisés (poids élevé, toutes sessions confondues) */
document.getElementById("reviseWeak").onclick=function(ev){
  ev.stopPropagation();
  const warn=document.getElementById("configWarn");
  const w=isMemo()?weakCards():dedupe(weakEntries());
  if(!w.length){ warn.textContent="⚠️ Aucun mot fragile pour l'instant : entraîne-toi un peu !"; return; }
  beginDeck(w, warn);
};
function askQuestion(){
  unschedule(); locked=false; phase="think";
  const e=deck[idx];
  document.getElementById("qCount").textContent=`Question ${idx+1} / ${deck.length}`;
  document.getElementById("qType").textContent=(e.type||"");
  document.getElementById("progBar").style.width=(100*idx/deck.length)+"%";
  document.getElementById("qPos").textContent=e.type||"";
  document.getElementById("qLatin").textContent=e.forme||e.lemme||"";
  document.getElementById("feedback").textContent=""; document.getElementById("feedback").className="feedback";
  const optsBox=document.getElementById("opts"); optsBox.classList.add("hidden"); optsBox.classList.remove("locked"); optsBox.innerHTML="";
  document.getElementById("memoCount").classList.add("hidden");
  document.getElementById("memoReveal").classList.add("hidden");
  document.getElementById("memoBtns").classList.add("hidden");
  document.getElementById("think").classList.remove("hidden");
  setHint("👆 Touche l'écran pour afficher les réponses");

  const {opts,correct}=makeOptions(e);
  const reveal=function(){
    if(phase!=="think") return;
    phase="answer";
    document.getElementById("think").classList.add("hidden");
    optsBox.classList.remove("hidden");
    for(const txt of opts){
      const b=document.createElement("button"); b.type="button"; b.className="opt"; b.textContent=txt;
      b.onclick=function(ev){ ev.stopPropagation(); choose(b,txt,correct); };
      optsBox.appendChild(b);
    }
    setHint("");
  };
  schedule(reveal, 3000); // révélation après 3 s — SAUTABLE par un tap
}

/* ---- machine du mode Mémoire ----
   mot minimal → décompte visible de 5 s (sautable par un tap) → révélation de
   la fiche complète (toutes les entrées + traductions) → 3 boutons de verdict. */
function stopCount(){ if(memoTimer){ clearInterval(memoTimer); memoTimer=null; } }
function askCard(){
  unschedule(); stopCount(); locked=false; phase="count";
  const c=deck[idx];
  document.getElementById("qCount").textContent=`Carte ${idx+1} / ${deck.length}`;
  document.getElementById("qType").textContent="Mémoire";
  document.getElementById("progBar").style.width=(100*idx/deck.length)+"%";
  document.getElementById("qPos").textContent="Rappel actif";
  document.getElementById("qLatin").textContent=c.w;
  document.getElementById("feedback").textContent=""; document.getElementById("feedback").className="feedback";
  document.getElementById("think").classList.add("hidden");
  const optsBox=document.getElementById("opts"); optsBox.classList.add("hidden"); optsBox.classList.remove("locked"); optsBox.innerHTML="";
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
  /* le mot avec sa flexion complète, en grand ; les traductions en dessous */
  document.getElementById("qLatin").textContent=c.items.map(function(it){ return it.la; }).join("   ·   ");
  const box=document.getElementById("memoReveal"); box.innerHTML="";
  for(const it of c.items){
    const row=document.createElement("div"); row.className="mrow";
    const la=document.createElement("span"); la.className="la"; la.textContent=it.ty||"";
    const fr=document.createElement("span"); fr.className="fr"; fr.textContent=it.fr;
    row.appendChild(la); row.appendChild(fr); box.appendChild(row);
  }
  box.classList.remove("hidden");          // les traductions doivent être visibles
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
    fb.textContent="👀 À revoir — le mot garde sa fréquence habituelle."; fb.className="feedback";
  }else{
    nKo++; streak=0; memoMisses.push(c);
    fb.textContent="❌ Non acquis — le mot reviendra plus souvent."; fb.className="feedback bad";
  }
  updateStreak();
  if(v==="ok") beep(true); else if(v==="ko") beep(false);
  setHint("👆 Touche l'écran pour continuer");
  schedule(next, 3000); // 3 s d'affichage — SAUTABLE par un tap
}
document.getElementById("mbtnOk").onclick=function(ev){ ev.stopPropagation(); memoVerdict("ok"); };
document.getElementById("mbtnWarn").onclick=function(ev){ ev.stopPropagation(); memoVerdict("warn"); };
document.getElementById("mbtnKo").onclick=function(ev){ ev.stopPropagation(); memoVerdict("ko"); };
function choose(btn,txt,correct){
  if(locked || phase!=="answer") return; locked=true; phase="reveal";
  const ok=(txt===correct);
  const entry=deck[idx];
  recordAnswer(entry, ok); // alimente l'entraînement adaptatif
  const optsBox=document.getElementById("opts");
  const btns=[...optsBox.querySelectorAll(".opt")];
  btns.forEach(b=>b.disabled=true);
  optsBox.classList.add("locked"); // le tap traverse les réponses => passe à la suite
  const fb=document.getElementById("feedback");
  if(ok){
    btn.classList.add("ok"); fb.textContent="✅ Bien !"; fb.className="feedback good";
    score++; streak++; if(streak>sessionBest) sessionBest=streak;
    if(streak>META.bestStreak){ META.bestStreak=streak; saveMeta(); }
  }else{
    btn.classList.add("ko");
    const good=btns.find(b=>b.textContent===correct); if(good) good.classList.add("ok");
    fb.textContent="❌ Réponse correcte : "+correct; fb.className="feedback bad";
    streak=0;
    const id=wordId(entry);
    if(!misses.some(function(m){ return wordId(m)===id; })) misses.push(entry);
  }
  updateStreak();
  beep(ok);
  setHint("👆 Touche l'écran pour continuer");
  schedule(next, 3000); // 3 s d'affichage — SAUTABLE par un tap
}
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
  // les mots ratés de la session, à revoir en un clic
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
        fr.textContent=m.items.map(function(it){ return it.fr; }).filter(Boolean).join(" · ");
      }else{
        la.textContent=m.forme||m.lemme||"";
        fr.textContent=m.traduction_fr||"";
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
  const md = isMemo() ? "Mode Mémoire — " : "Mode QCM — ";
  el.textContent = md + (t===0 ? "aucun historique : les questions sont tirées au hasard. Les mots ratés seront privilégiés, les mots réussis écartés."
    : `${t} mot(s) suivis · ${weakCount()} fragile(s) (proposés plus souvent) · ${masteredCount()} bien acquis (proposés moins souvent).`); }
document.getElementById("resetProg").onclick=()=>{ if(confirm("Effacer toute la progression ? Les mots ne seront plus privilégiés.")) resetProgress(); };
updateProgStatus();
initConfig();
document.addEventListener("keydown",e=>{
  if(screens.quiz.classList.contains("hidden")) return;
  if(isMemo()){
    if(phase==="answer" && !locked){
      if(e.key==="1") memoVerdict("ok");
      else if(e.key==="2") memoVerdict("warn");
      else if(e.key==="3") memoVerdict("ko");
    }
    return;
  }
  if(locked||!["1","2","3","4"].includes(e.key)) return;
  const b=document.getElementById("opts").querySelectorAll(".opt")[+e.key-1];
  if(b && !b.disabled) b.click();
});
</script>
</body>
</html>
"""


def build(voc_dir):
    entrees = []
    classes = []
    meta = None
    for name in SRCS:
        path = os.path.join(voc_dir, name)
        if not os.path.exists(path):
            print(f"   · {name} absent → ignoré")
            continue
        d = json.load(open(path, encoding="utf-8"))
        if meta is None:
            meta = d.get("meta", {})
        ents = d.get("entrees", [])
        entrees.extend(ents)
        for e in ents:
            a = e.get("annee")
            if a and a not in classes:
                classes.append(a)
    data = {"meta": meta or {}, "entrees": entrees, "classes": classes}
    data_json = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    html = TEMPLATE.replace("__VOCAB_DATA__", data_json)
    out = os.path.join(voc_dir, OUT)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    # Copies de publication (GitHub Pages), maintenues synchronisées ici :
    #   latin/voc/app/index.html   -> https://adrbaragt.github.io/lapo/latin/voc/app/
    #   <repo>/index.html          -> le lien principal https://adrbaragt.github.io/lapo/
    app_dir = os.path.join(voc_dir, "app")
    os.makedirs(app_dir, exist_ok=True)
    with open(os.path.join(app_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    with open(os.path.join(os.path.dirname(os.path.dirname(voc_dir)), "index.html"),
              "w", encoding="utf-8") as f:
        f.write(html)
    print(f"✔ {OUT} généré ({len(html):,} octets, {len(entrees)} entrées, classes: {', '.join(classes) or '?'}) + app/index.html + index.html racine")
    return out


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else HERE
    build(d)
