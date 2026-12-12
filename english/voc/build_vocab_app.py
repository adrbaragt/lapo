#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Génère l'application standalone « Anglais — Vocabulaire Nathan (semaines 10-14) ».

Lit les dictionnaires `dictionary/dico_english_week*.json` (dans le même dossier)
et produit un fichier HTML autonome contenant TOUTES les données (aucune requête
réseau). L'app fonctionne hors-ligne, en double-clic sur le .html.

Fonctionnement analogue à l'app latin (latin/voc/build_vocab_app.py), avec en
plus le choix du sens des questions : anglais → français, français → anglais,
ou mélangé.

Usage :  python3 build_vocab_app.py [dossier]
"""
import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DICO_DIR = "dictionary"
PATTERN = "dico_english_week*.json"
OUT = "vocabulaire_english.html"

TEMPLATE = r"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">
<!-- iOS : comportement « app » plein écran + pas de détection d'appels -->
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="Anglais Nathan">
<meta name="format-detection" content="telephone=no,address=no,email=no">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#eef2ff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0b1120" media="(prefers-color-scheme: dark)">
<title>Anglais Nathan — Vocabulaire (semaines 10-14)</title>
<script>
/* Applique le thème AVANT le premier rendu (évite le flash clair/sombre) */
try{ var _t=(JSON.parse(localStorage.getItem("engvoc.settings.v1")||"{}")||{}).theme||"auto";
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
  .word{font-size:clamp(26px,8vw,46px);font-weight:800;text-align:center;margin:26px 0 4px;line-height:1.2}
  .word .pos{display:block;font-size:13px;color:var(--muted);font-weight:700;margin-bottom:6px;text-transform:uppercase;letter-spacing:.06em}
  .note{text-align:center;color:var(--muted);font-size:13px;font-weight:600;min-height:16px;margin-top:8px;padding:0 8px}
  .think{text-align:center;color:var(--muted);font-weight:700;height:56px;display:flex;align-items:center;justify-content:center;gap:8px}
  .think .count{font-size:34px;font-weight:900;color:var(--accent);line-height:1}
  /* Accessibilité + économie CPU : aucune animation si l'utilisateur le demande */
  @media (prefers-reduced-motion: reduce){
    .progress>i{transition:none}
    .opt,.chk label{transition:none}
  }
  .opts{display:grid;gap:12px;margin-top:14px}
  .opt{padding:16px;font-size:17px;font-weight:700;text-align:left;border:2px solid var(--line);border-radius:14px;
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
    <div class="kicker">Vocabulaire anglais · Nathan</div>
    <h1>Semaines 10 à 14</h1>
    <p id="subtitle">Entraîne-toi dans les deux sens</p>
  </header>

  <!-- ============ ÉCRAN 1 : CONFIGURATION ============ -->
  <section id="screen-config">
    <div class="card">
      <fieldset>
        <legend>🔁 Sens des questions</legend>
        <div class="grid" id="dirList"></div>
      </fieldset>

      <fieldset>
        <legend>📚 Semaines de vocabulaire</legend>
        <div class="grid" id="weekList"></div>
        <div class="rowlinks">
          <button class="link-btn" id="allWeeks" type="button">Tout cocher</button>
          <button class="link-btn" id="noneWeeks" type="button">Tout décocher</button>
        </div>
      </fieldset>

      <fieldset>
        <legend>🏷️ Type de mots</legend>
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
        <div class="tiny" style="margin-left:0;margin-top:8px">Chaque erreur double la fréquence d'un mot, chaque réussite la divise par deux — jusqu'à 10× moins souvent pour un mot bien acquis.</div>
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
      <div class="topbar"><span id="qCount">Question 1 / 20</span><span id="qStreak" class="streak"></span><span id="qDir"></span></div>
      <div class="progress"><i id="progBar"></i></div>
      <div class="word"><span class="pos" id="qPos"></span><span id="qWord">…</span></div>
      <div class="note" id="qNote"></div>
      <div class="think" id="think"><span class="count" id="countNum">3</span></div>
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

  <footer>Application autonome — données Nathan semaines 10-14 embarquées (fonctionne hors-ligne).</footer>
</div>

<script>
const VOCAB = __VOCAB_DATA__;
const ENTREE = VOCAB.entrees || [];
const WEEKS = VOCAB.weeks || [];

/* ---- réglages & records persistés (localStorage, 100 % local) ---- */
const SET_KEY = "engvoc.settings.v1", META_KEY = "engvoc.meta.v1";
function readJSON(k){ try{ return JSON.parse(localStorage.getItem(k)||"{}")||{}; }catch(e){ return {}; } }
let SET  = Object.assign({sound:true, theme:"auto", dir:"en", weeks:WEEKS.map(function(w){return w.semaine;})}, readJSON(SET_KEY));
if(!Array.isArray(SET.weeks) || !SET.weeks.length) SET.weeks = WEEKS.map(function(w){return w.semaine;});
let META = Object.assign({bestStreak:0}, readJSON(META_KEY));
function saveSet(){ try{ localStorage.setItem(SET_KEY, JSON.stringify(SET)); }catch(e){} }
function saveMeta(){ try{ localStorage.setItem(META_KEY, JSON.stringify(META)); }catch(e){} }
function applyTheme(){
  const t = (SET.theme==="light"||SET.theme==="dark") ? SET.theme : null;
  if(t) document.documentElement.setAttribute("data-theme", t);
  else  document.documentElement.removeAttribute("data-theme");
}

/* ---- classes de mots (dérivées des données) ---- */
const SEUIL = 8;
const PLURIEL = {nom:"noms", verbe:"verbes", adjectif:"adjectifs", adverbe:"adverbes"};
const ORDRE = ["nom","verbe","adjectif","adverbe"];
const COUNTS = [10,20,30];
const DIRS = [
  { key:"en",  label:"🇬🇧 → 🇫🇷  Anglais → Français" },
  { key:"fr",  label:"🇫🇷 → 🇬🇧  Français → Anglais" },
  { key:"mix", label:"🇬🇧 ⇄ 🇫🇷  Mélangé" }
];
const DIR_ICON = {en:"🇬🇧→🇫🇷", fr:"🇫🇷→🇬🇧", mix:"🇬🇧⇄🇫🇷"};

function buildCats(){
  const counts={};
  for(const e of ENTREE) counts[e.type]=(counts[e.type]||0)+1;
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
  cats.push({ key:"tous", label:"Tous", count:ENTREE.length, match:function(){ return true; } });
  return cats;
}
let CATS = buildCats();
function catByKey(k){ return CATS.find(function(c){return c.key===k;}) || CATS[CATS.length-1]; }

/* ---- utilitaires ---- */
function shuffle(a){ for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];} return a; }
/* Forme « canonique » d'une traduction française : sert à repérer les
   traductions identiques ou équivalentes (qqch/qqn, parenthèses…) afin de
   ne jamais proposer deux réponses également valables. */
function normFr(s){
  return (s||"").toLowerCase()
    .normalize("NFD").replace(/[\u0300-\u036f]/g,"")
    .replace(/\(([^)]*)\)/g," ")
    .replace(/\b(qqch|qqn|qqch\.|qqn\.)\b/g," ")
    .replace(/[^a-z0-9]+/g," ")
    .replace(/\s+/g," ").trim();
}
function normEn(s){
  return (s||"").toLowerCase()
    .normalize("NFD").replace(/[\u0300-\u036f]/g,"")
    .replace(/[^a-z0-9]+/g," ")
    .replace(/\s+/g," ").trim();
}

/* ---- conjugaison affichée (réponses FR→EN) ---- */
/* Comme l'app « Verbes irréguliers », une réponse verbale affiche toutes ses
   formes : base, prétérit, participe, gérondif (« to laugh, laughed, laughed,
   laughing »). Les phrases longues adoptent la forme compacte
   « to feel funny/ill (felt, felt, feeling) » pour rester lisibles. */
const IRREG = {
  be:["was/were","been"], become:["became","become"], bend:["bent","bent"],
  break:["broke","broken"], burst:["burst","burst"], catch:["caught","caught"],
  do:["did","done"], drive:["drove","driven"], fall:["fell","fallen"],
  feel:["felt","felt"], get:["got","got"],
  give:["gave","given"], go:["went","gone"], have:["had","had"],
  hear:["heard","heard"], hurt:["hurt","hurt"], keep:["kept","kept"],
  know:["knew","known"], learn:["learnt/learned","learnt/learned"],
  lie:["lay","lain"], lose:["lost","lost"], make:["made","made"],
  pay:["paid","paid"], put:["put","put"], see:["saw","seen"],
  shake:["shook","shaken"], sit:["sat","sat"], stand:["stood","stood"],
  swell:["swelled","swollen"], take:["took","taken"],
  think:["thought","thought"], understand:["understood","understood"],
  wake:["woke","woken"],
  /* 3e champ : gérondif quand la règle ordinaire échoue */
  forget:["forgot","forgotten","forgetting"]
};
function vowelGroups(w){ const m=w.replace(/e$/,"").match(/[aeiou]+/g); return m?m.length:0; }
/* monosyllabe qui double sa consonne finale : get→getting, stop→stopped */
function doubles(w){
  if(w.length<=2 || w.length>6) return false;
  if(/qu[aeiou][^aeiouwxy]$/.test(w)) return vowelGroups(w)<=1;      // squat→squatting
  return /[^aeiouy][aeiou][^aeiouwxy]$/.test(w) && vowelGroups(w)<=1;
}
function pastOf(w){
  const r=IRREG[w]; if(r) return r[0];
  if(/e$/.test(w)) return w+"d";
  if(/[^aeiou]y$/.test(w)) return w.slice(0,-1)+"ied";
  if(doubles(w)) return w+w.slice(-1)+"ed";
  return w+"ed";
}
function ppOf(w){ const r=IRREG[w]; return r?r[1]:pastOf(w); }
function ingOf(w){
  const r=IRREG[w]; if(r && r[2]) return r[2];   // forget→forgetting
  if(w==="be") return "being";
  if(/ie$/.test(w)) return w.slice(0,-2)+"ying";      // die→dying, lie→lying
  if(/ee$|ye$/.test(w)) return w+"ing";               // see→seeing
  if(doubles(w)) return w+w.slice(-1)+"ing";
  if(/e$/.test(w)) return w.slice(0,-1)+"ing";        // make→making
  return w+"ing";
}
/* « to V (suite) » → « to V suite, past suite, pp suite, ing suite » ;
   « to V1 star / V2 star suite » conjugue les deux verbes ; « be » : 3 formes. */
function formsChunk(chunk){
  const m=chunk.trim().match(/^to\s+([a-z]+)\*?(?:\s*\/\s*([a-z]+)\*)?(.*)$/i);
  if(!m) return chunk;
  const verbs=[m[1].toLowerCase()]; if(m[2]) verbs.push(m[2].toLowerCase());
  if(verbs.some(function(v){ return /[^a-z]/.test(v); })) return chunk;
  const rest=(m[3]||"").trim().replace(/\s+/g," ");
  const r=(rest ? (/^[),;]/.test(rest) ? rest : " "+rest) : "");
  return verbs.map(function(v){
    const base="to "+v+r;
    const fins=[pastOf(v),ppOf(v)];
    if(v!=="be") fins.push(ingOf(v));
    if(base.length>28 || rest.indexOf(",")>=0) return base+" ("+fins.join(", ")+")";
    return [base].concat(fins.map(function(f){ return f+r; })).join(", ");
  }).join(" / ");
}
function displayForms(s){
  if(!s) return s;
  return s.split(" / ").map(function(seg){
    if(!/^\s*to\s+[a-z]/.test(seg)) return seg;
    return seg.split(/\s*[/,;]\s*(?=\bto\s+[a-z])/)
              .map(formsChunk).join(" / ");
  }).join(" / ");
}

/* ---- pool courant (semaines + types cochés) ---- */
function poolWeeks(){ return WEEKS.filter(function(w){ return SET.weeks.indexOf(w.semaine)>=0; }); }
function checkedWeeks(){ return [...document.querySelectorAll("#weekList input:checked")].map(function(i){ return +i.value; }); }
function scopeEntries(weeks){
  const wk = weeks || checkedWeeks();
  return ENTREE.filter(function(e){ return wk.indexOf(e.semaine)>=0; });
}

/* ---- construction de l'écran config ---- */
const dirList=document.getElementById("dirList");
const weekList=document.getElementById("weekList");
const typeList=document.getElementById("typeList");

(function(){
  for(const d of DIRS){
    const id="dir_"+d.key, div=document.createElement("div"); div.className="chk";
    div.innerHTML=`<input type="radio" name="dir" id="${id}" value="${d.key}" ${d.key===SET.dir?"checked":""}><label for="${id}">${d.label}</label>`;
    dirList.appendChild(div);
  }
  dirList.addEventListener("change",function(){
    const sel=dirList.querySelector('input[name="dir"]:checked');
    if(sel){ SET.dir=sel.value; saveSet(); }
  });
})();

function renderWeekList(){
  weekList.innerHTML="";
  for(const w of WEEKS){
    const id="week_"+w.semaine, div=document.createElement("div"); div.className="chk";
    const on=SET.weeks.indexOf(w.semaine)>=0 ? "checked" : "";
    div.innerHTML=`<input type="checkbox" id="${id}" value="${w.semaine}" ${on}><label for="${id}">Sem. ${w.semaine} · ${w.theme_fr}<span class="tiny">${w.count}</span></label>`;
    weekList.appendChild(div);
  }
  weekList.querySelectorAll("input").forEach(function(i){
    i.addEventListener("change",function(){
      SET.weeks=[...weekList.querySelectorAll("input:checked")].map(function(x){ return +x.value; });
      if(!SET.weeks.length){ i.checked=true; SET.weeks=[+i.value]; } /* au moins une semaine */
      saveSet(); updateSubtitle(); updateWeakBtn();
    });
  });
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
  document.getElementById("subtitle").textContent =
    `${n} mots · ${CATS.length-1} classes grammaticales · quiz dans les deux sens`;
}

const countList=document.getElementById("countList");
for(const c of COUNTS){
  const id="count_"+c;
  const d=document.createElement("div"); d.className="chk";
  d.innerHTML=`<input type="radio" name="count" id="${id}" value="${c}" ${c===20?"checked":""}><label for="${id}">${c}</label>`;
  countList.appendChild(d);
}
document.getElementById("allWeeks").onclick=function(){
  weekList.querySelectorAll("input").forEach(function(i){ i.checked=true; });
  SET.weeks=WEEKS.map(function(w){return w.semaine;}); saveSet(); updateSubtitle(); updateWeakBtn();
};
document.getElementById("noneWeeks").onclick=function(){
  weekList.querySelectorAll("input").forEach(function(i){ i.checked=false; });
  /* on garde la première semaine pour éviter une sélection vide */
  const first=weekList.querySelector("input"); if(first){ first.checked=true; }
  SET.weeks=WEEKS.length?[WEEKS[0].semaine]:[]; saveSet(); updateSubtitle(); updateWeakBtn();
};

/* réglages : son + thème */
const soundBox=document.getElementById("sound");
soundBox.checked=!!SET.sound;
soundBox.onchange=function(){ SET.sound=soundBox.checked; saveSet(); if(SET.sound) beep(true); };
[].forEach.call(document.querySelectorAll('input[name="theme"]'), function(i){
  if(i.value===SET.theme) i.checked=true;
  i.onchange=function(){ SET.theme=i.value; saveSet(); applyTheme(); };
});
function initConfig(){ applyTheme(); renderWeekList(); renderTypeList(); updateSubtitle(); updateWeakBtn(); }

/* ---- progression adaptative (localStorage, 100% local) ---- */
/* La clé d'un mot = traduction + mot anglais (indépendante de la semaine et du
   sens de la question) : un mot raté dans un sens ressort dans l'autre. */
const STORE_KEY = "engvoc.progress.v1";
function loadStats(){ try{ return JSON.parse(localStorage.getItem(STORE_KEY)||"{}")||{}; }catch(e){ return {}; } }
let STATS = loadStats();
function saveStats(){ try{ localStorage.setItem(STORE_KEY, JSON.stringify(STATS)); }catch(e){} }
function wordId(e){ return (e.en||"")+"|"+(e.fr||""); }
/* Poids d'un mot : ×2 à chaque erreur (jusqu'à 32), ÷2 à chaque réussite
   (jusqu'à 0.1 = 10× moins souvent). Un mot bien acquis se fait rare sans
   disparaître. */
const W_MIN = 0.1, W_MAX = 32;
function weightOf(e){ const s=STATS[wordId(e)]; if(!s||typeof s.w!=="number") return 1; return Math.min(Math.max(s.w,W_MIN),W_MAX); }
function recordAnswer(item, ok){ for(const m of item.members){ const id=wordId(m);
  const s=STATS[id]||(STATS[id]={w:1,c:0,e:0});
  if(ok){ s.w=Math.max(W_MIN,(s.w||1)/2); s.c=(s.c||0)+1; } else { s.w=Math.min(W_MAX,(s.w||1)*2); s.e=(s.e||0)+1; }
  s.t=Date.now(); } saveStats(); }
function trackedCount(){ return Object.keys(STATS).length; }
function weakCount(){ let n=0; for(const id in STATS){ if((STATS[id].w||1)>=4) n++; } return n; }
function masteredCount(){ let n=0; for(const id in STATS){ if((STATS[id].w||1)<=0.25) n++; } return n; }
function updateWeakBtn(){ const b=document.getElementById("reviseWeak"); if(!b) return;
  const n=weakEntries(scopeEntries()).length;
  b.classList.toggle("hidden", n===0);
  if(n) b.textContent=`🎯 Réviser mes ${n} mot(s) fragile(s)`;
}
function resetProgress(){ STATS={}; saveStats(); updateProgStatus(); updateWeakBtn(); }

/* ---- construction des questions ---- */
/* Un « item » = une question prête :
   {dir:"en"|"fr", prompt, correct, type, note, members:[entrées...]}
   Sens FR→EN : les entrées de même traduction sont FUSIONNÉES en une seule
   question (toutes les réponses anglaises acceptables sont affichées), ce qui
   évite les distracteurs également valides (« se lever », etc.). */
function enItems(pool){
  const seen=new Set(), out=[];
  for(const e of pool){
    const k=e.en+"|"+e.fr; if(seen.has(k)) continue; seen.add(k);
    out.push({dir:"en", prompt:e.en, correct:e.fr, type:e.type, note:e.note||"", members:[e]});
  }
  return out;
}
function frItems(pool){
  const groups=new Map();
  for(const e of pool){
    const k=normFr(e.fr); if(!k || !e.en) continue;
    if(!groups.has(k)) groups.set(k, {fr:e.fr, ens:[], type:e.type, members:[], note:e.note||""});
    const g=groups.get(k);
    if(g.ens.indexOf(e.en)<0) g.ens.push(e.en);
    g.members.push(e);
  }
  const out=[];
  for(const g of groups.values()){
    out.push({dir:"fr", prompt:g.fr, correct:g.ens.join(" / "), type:g.type, note:g.note, members:g.members});
  }
  return out;
}
/* Entrées fragiles (poids élevé) transformées en items selon le sens choisi */
function weakEntries(pool, dir){
  dir = dir || (document.querySelector('input[name="dir"]:checked')||{}).value || SET.dir;
  const weakPool=(pool||scopeEntries()).filter(function(e){ return weightOf(e)>=4; });
  let items=[];
  if(dir==="fr") items=frItems(weakPool);
  else if(dir==="en") items=enItems(weakPool);
  else items=enItems(weakPool).concat(frItems(weakPool));
  return shuffle(items);
}
/* poids d'un item = poids du membre le plus fragile */
function itemWeight(it){ let w=1; for(const m of it.members) w=Math.max(w, weightOf(m)); return w; }
function itemKey(it){ return it.dir+"|"+normEn(it.prompt)+"|"+normFr(it.correct); }
function dedupeItems(items){
  const seen=new Set(), out=[];
  for(const it of items){ const k=itemKey(it); if(!seen.has(k)){ seen.add(k); out.push(it); } }
  return out;
}
function itemsForDir(pool, dir){
  if(dir==="fr") return frItems(pool);
  if(dir==="en") return enItems(pool);
  return shuffle(enItems(pool).concat(frItems(pool)));
}
function makeDeck(cfg){
  let items=dedupeItems(itemsForDir(cfg.pool, cfg.dir));
  if(cfg.adaptive && trackedCount()>0) return weightedSample(items, cfg.count, itemWeight);
  return shuffle(items).slice(0, cfg.count);
}
/* tirage SANS doublon, pondéré par itemWeight → les mots ratés sortent davantage */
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
/* 4 propositions : correctes partout, distracteurs du même type d'abord ;
   jamais de distracteur « également valable » : ni même traduction normalisée
   (« se lever », etc.), ni autre traduction du MÊME mot vedette (dull, lively,
   to put sb. off… existent dans deux semaines avec des sens différents). */
function makeOptions(item, pool){
  const correct=item.correct;
  let dist;
  if(item.dir==="en"){
    const okKey=normFr(correct);
    const enKey=normEn(item.prompt);
    const near=pool.filter(function(e){ return e.type===item.type && normFr(e.fr)!==okKey && normEn(e.en)!==enKey; });
    dist=distinct(near.map(function(e){ return e.fr; }), okKey);
    if(dist.length<3){
      dist=dist.concat(distinct(ENTREE.filter(function(e){ return normEn(e.en)!==enKey; }).map(function(e){ return e.fr; }), okKey)
                  .filter(function(t){ return dist.indexOf(t)<0; }));
    }
  }else{
    const groups=frItems(pool);
    const okKey=normFr(item.prompt);
    const okEn=new Set(item.members.map(function(m){ return normEn(m.en); }));
    let other=groups.filter(function(g){
      if(normFr(g.prompt)===okKey) return false;
      for(const m of g.members){ if(okEn.has(normEn(m.en))) return false; }
      return true;
    });
    dist=other.filter(function(g){ return g.type===item.type; }).map(function(g){ return g.correct; });
    if(dist.length<3){
      dist=dist.concat(other.filter(function(g){ return g.type!==item.type; }).map(function(g){ return g.correct; }));
    }
    /* deux groupes différents peuvent avoir la MÊME réponse anglaise
       (« dull » semaine 10 et 13) : jamais deux options identiques. */
    const seenS=new Set([correct]);
    dist=dist.filter(function(t){ if(seenS.has(t)) return false; seenS.add(t); return true; });
  }
  const opts=shuffle([correct].concat(shuffle(dist).slice(0,3)));
  return {opts:opts, correct:correct};
}
function distinct(list, okKey){
  const seen=new Set(), out=[];
  for(const t of list){
    const s=(t||"").trim(); if(!s) continue;
    const k=normFr(s);
    if(!k || k===okKey || seen.has(k)) continue;
    seen.add(k); out.push(s);
  }
  return out;
}

/* ---- sélection courante ---- */
function readConfig(){
  const typeKeys=[...document.querySelectorAll('#typeList input[name="type"]:checked')].map(function(i){ return i.value; }).filter(function(v){ return v!=="tous"; });
  const count=+(document.querySelector('input[name="count"]:checked')||{}).value||20;
  const dir=(document.querySelector('input[name="dir"]:checked')||{}).value||"en";
  const adaptive=document.getElementById("adaptive").checked;
  const cats=typeKeys.map(catByKey);
  const pool=scopeEntries().filter(function(e){ return cats.some(function(c){ return c.match(e); }); });
  return {pool:pool, typeKeys:typeKeys, count:count, dir:dir, adaptive:adaptive};
}

/* ---- machine à états du quiz ---- */
const screens={config:document.getElementById("screen-config"),quiz:document.getElementById("screen-quiz"),score:document.getElementById("screen-score")};
function show(name){ for(const k in screens) screens[k].classList.toggle("hidden", k!==name); window.scrollTo(0,0); }
/* minuteur unique, annulable et « flushable » (le tap peut sauter l'attente) */
let curTimer=null, pendingFn=null, countTimer=null;
function stopCount(){ if(countTimer){ clearInterval(countTimer); countTimer=null; } }
function unschedule(){ if(curTimer){ clearTimeout(curTimer); curTimer=null; } stopCount(); pendingFn=null; }
function schedule(fn,ms){ unschedule(); pendingFn=fn; curTimer=setTimeout(function(){ curTimer=null; pendingFn=null; fn(); }, ms); }
function flush(){ const f=pendingFn; unschedule(); if(f) f(); }
/* compte à rebours visuel (3 s), stoppé dès que l'attente est interrompue */
function startCount(el,n){
  stopCount(); if(!el) return;
  el.textContent=n;
  countTimer=setInterval(function(){ n--; if(n<=0){ stopCount(); } else { el.textContent=n; } }, 1000);
}

let deck=[], idx=0, score=0, locked=false, phase="idle"; // idle | think | answer | reveal
let misses=[], streak=0, sessionBest=0, curPool=[];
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
    if(warn) warn.textContent="⚠️ Aucun mot : change de semaines, de type ou de sens.";
    else { const w=document.getElementById("configWarn"); if(w) w.textContent="⚠️ Aucun mot pour cette sélection."; }
    return false;
  }
  deck=list; idx=0; score=0; misses=[]; streak=0; sessionBest=0;
  curPool=scopeEntries();
  updateStreak();
  const cw=document.getElementById("configWarn"); if(cw) cw.textContent="";
  show("quiz"); askQuestion(); return true;
}
function startQuiz(){
  const cfg=readConfig(), warn=document.getElementById("configWarn");
  if(cfg.typeKeys.length===0){ warn.textContent="⚠️ Choisis au moins un type de mots."; return; }
  warn.textContent="";
  const deckItems=makeDeck(cfg);
  if(!deckItems.length){ warn.textContent="⚠️ Aucun mot : change de semaines, de type ou de sens."; return; }
  SET.dir=cfg.dir; saveSet();
  beginDeck(deckItems, warn);
}
/* Réviser uniquement les mots ratés de la session qui vient de finir */
document.getElementById("reviseBtn").onclick=function(ev){
  ev.stopPropagation();
  if(misses.length) beginDeck(dedupeItems(misses));
};
/* Réviser les mots fragiles mémorisés (poids élevé, toutes sessions confondues) */
document.getElementById("reviseWeak").onclick=function(ev){
  ev.stopPropagation();
  const warn=document.getElementById("configWarn");
  const w=dedupeItems(weakEntries(scopeEntries()));
  if(!w.length){ warn.textContent="⚠️ Aucun mot fragile pour l'instant : entraîne-toi un peu !"; return; }
  beginDeck(w, warn);
};
function askQuestion(){
  unschedule(); locked=false; phase="think";
  const it=deck[idx];
  document.getElementById("qCount").textContent=`Question ${idx+1} / ${deck.length}`;
  document.getElementById("qDir").textContent=DIR_ICON[it.dir]||"";
  document.getElementById("progBar").style.width=(100*idx/deck.length)+"%";
  document.getElementById("qPos").textContent=it.type||"";
  document.getElementById("qWord").textContent=it.prompt;
  document.getElementById("qNote").textContent=it.note||"";
  document.getElementById("feedback").textContent=""; document.getElementById("feedback").className="feedback";
  const optsBox=document.getElementById("opts"); optsBox.classList.add("hidden"); optsBox.classList.remove("locked"); optsBox.innerHTML="";
  document.getElementById("think").classList.remove("hidden");
  setHint("👆 Touche l'écran pour afficher les réponses");

  const {opts,correct}=makeOptions(it, curPool);
  /* FR→EN : les réponses verbales affichent toutes leurs formes
     (base, prétérit, participe, gérondif), comme l'app verbes irréguliers. */
  let disp=opts, dCorrect=correct;
  if(it.dir==="fr"){
    disp=opts.map(displayForms); dCorrect=displayForms(correct);
    if(new Set(disp).size!==disp.length){ disp=opts; dCorrect=correct; } // sécurité collisions
  }
  const reveal=function(){
    if(phase!=="think") return;
    phase="answer";
    stopCount();
    document.getElementById("think").classList.add("hidden");
    optsBox.classList.remove("hidden");
    for(const txt of disp){
      const b=document.createElement("button"); b.type="button"; b.className="opt"; b.textContent=txt;
      b.onclick=function(ev){ ev.stopPropagation(); choose(b,txt,dCorrect); };
      optsBox.appendChild(b);
    }
    setHint("");
  };
  schedule(reveal, 3000); // révélation après 3 s — SAUTABLE par un tap
  startCount(document.getElementById("countNum"), 3); /* APRÈS schedule : schedule() annule le compte à rebours précédent */
}
function choose(btn,txt,correct){
  if(locked || phase!=="answer") return; locked=true; phase="reveal";
  const ok=(txt===correct);
  const item=deck[idx];
  recordAnswer(item, ok); // alimente l'entraînement adaptatif
  const optsBox=document.getElementById("opts");
  const btns=[...optsBox.querySelectorAll(".opt")];
  btns.forEach(function(b){ b.disabled=true; });
  optsBox.classList.add("locked"); // le tap traverse les réponses => passe à la suite
  const fb=document.getElementById("feedback");
  if(ok){
    btn.classList.add("ok"); fb.textContent="✅ Bien !"; fb.className="feedback good";
    score++; streak++; if(streak>sessionBest) sessionBest=streak;
    if(streak>META.bestStreak){ META.bestStreak=streak; saveMeta(); }
  }else{
    btn.classList.add("ko");
    const good=btns.find(function(b){ return b.textContent===correct; }); if(good) good.classList.add("ok");
    fb.textContent="❌ Réponse correcte : "+correct; fb.className="feedback bad";
    streak=0;
    const k=itemKey(item);
    if(!misses.some(function(m){ return itemKey(m)===k; })) misses.push(item);
  }
  updateStreak();
  beep(ok);
  setHint("👆 Touche l'écran pour continuer");
  schedule(next, 3000); // 3 s d'affichage — SAUTABLE par un tap
}
function next(){ idx++; if(idx>=deck.length) finish(); else askQuestion(); }
function finish(){
  unschedule(); phase="idle"; setHint("");
  document.getElementById("progBar").style.width="100%";
  document.getElementById("scoreBig").textContent=`${score} / ${deck.length}`;
  const p=Math.round(100*score/deck.length);
  const msg=document.getElementById("scoreMsg");
  msg.textContent = p>=90 ? "🏆 Excellent ! Tu maîtrises." : p>=70 ? "👍 Bien joué ! Encore un effort." :
                      p>=50 ? "🙂 Pas mal — continue à t'entraîner." : "💪 Continue, tu vas progresser !";
  const st=document.getElementById("scoreStreak");
  if(st) st.textContent = sessionBest>=2
    ? `🔥 Meilleure série de la session : ${sessionBest}` + (META.bestStreak>sessionBest ? ` · record : ${META.bestStreak}` : "")
    : "";
  // les mots ratés de la session, à revoir en un clic
  const ul=document.getElementById("missesList"),
        mt=document.getElementById("missesTitle"),
        rb=document.getElementById("reviseBtn");
  ul.innerHTML="";
  if(misses.length){
    mt.classList.remove("hidden"); ul.classList.remove("hidden"); rb.classList.remove("hidden");
    for(const m of misses.slice(0,20)){
      const li=document.createElement("li");
      const la=document.createElement("span"); la.className="la"; la.textContent=m.prompt;
      const fr=document.createElement("span"); fr.className="fr"; fr.textContent=m.correct;
      li.appendChild(la); li.appendChild(fr); ul.appendChild(li);
    }
    if(misses.length>20){
      const li=document.createElement("li"), fr=document.createElement("span");
      fr.className="fr"; fr.textContent=`… et ${misses.length-20} autre(s)`;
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

/* Tap = sauter l'attente : « think » → afficher les réponses ; « reveal » → question suivante */
document.addEventListener("click", function(){
  if(screens.quiz.classList.contains("hidden")) return;
  if(phase==="think" || phase==="reveal") flush();
});
function updateProgStatus(){ const el=document.getElementById("progStatus"); if(!el) return; const t=trackedCount();
  el.textContent = t===0 ? "Aucun historique : les questions sont tirées au hasard. Les mots ratés seront privilégiés, les mots réussis écartés."
    : `${t} mot(s) suivis · ${weakCount()} fragile(s) (proposés plus souvent) · ${masteredCount()} bien acquis (proposés moins souvent).`; }
document.getElementById("resetProg").onclick=function(){ if(confirm("Effacer toute la progression ? Les mots ne seront plus privilégiés.")) resetProgress(); };
updateProgStatus();
initConfig();
document.addEventListener("keydown",function(e){
  if(screens.quiz.classList.contains("hidden")) return;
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
    weeks = []
    for path in sorted(glob.glob(os.path.join(voc_dir, DICO_DIR, PATTERN))):
        d = json.load(open(path, encoding="utf-8"))
        meta = d.get("meta", {})
        sem = meta.get("semaine")
        ents = d.get("entrees", [])
        for e in ents:
            e["semaine"] = sem
        entrees.extend(ents)
        weeks.append({"semaine": sem, "theme_fr": meta.get("theme_fr", ""),
                      "theme_en": meta.get("theme_en", ""), "count": len(ents)})
    weeks.sort(key=lambda w: w["semaine"])
    data = {"meta": {"source": "Nathan Vocabulary semaines 10-14", "nb_entrees": len(entrees)},
            "entrees": entrees, "weeks": weeks}
    data_json = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    html = TEMPLATE.replace("__VOCAB_DATA__", data_json)
    out = os.path.join(voc_dir, OUT)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    # Copie de publication (GitHub Pages) : english/voc/app/index.html
    app_dir = os.path.join(voc_dir, "app")
    os.makedirs(app_dir, exist_ok=True)
    with open(os.path.join(app_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    sem_list = ", ".join(str(w["semaine"]) for w in weeks)
    print(f"✔ {OUT} généré ({len(html):,} octets, {len(entrees)} entrées, semaines: {sem_list}) + app/index.html")
    return out


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else HERE
    build(d)
