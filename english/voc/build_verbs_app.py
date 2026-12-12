#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Génère l'application standalone « Anglais — Verbes irréguliers »
(interrogation français → anglais, 140 verbes de la fiche Irregular Verbs).

Lit `dictionary/dico_verbes_irreguliers.json` et produit un fichier HTML
autonome contenant TOUTES les données (aucune requête réseau). L'app
fonctionne hors-ligne, en double-clic sur le .html.

Chaque proposition affiche les trois formes (infinitif — prétérit —
participe) ; en cas d'erreur, la bonne réponse complète est rappelée.
Un compte à rebours 3-2-1 précède l'affichage des réponses.

Usage :  python3 build_verbs_app.py [dossier]
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DICO = os.path.join("dictionary", "dico_verbes_irreguliers.json")
OUT = "verbes_irreguliers.html"

TEMPLATE = r"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">
<!-- iOS : comportement « app » plein écran + pas de détection d'appels -->
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="Verbes irréguliers">
<meta name="format-detection" content="telephone=no,address=no,email=no">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#eef2ff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0b1120" media="(prefers-color-scheme: dark)">
<title>Anglais Nathan — Verbes irréguliers (français → anglais)</title>
<script>
/* Applique le thème AVANT le premier rendu (évite le flash clair/sombre) */
try{ var _t=(JSON.parse(localStorage.getItem("engverbs.settings.v1")||"{}")||{}).theme||"auto";
  if(_t!=="auto") document.documentElement.setAttribute("data-theme",_t); }catch(e){}
</script>
<style>
  :root{
    color-scheme:light dark;
    --card:#ffffff; --field:#ffffff; --ink:#0f172a; --muted:#64748b;
    --bg1:#eef2ff; --bg2:#f8fafc;
    --accent:#4338ca; --accent2:#6366f1; --ok:#16a34a; --okbg:#dcfce7; --okink:#14532d;
    --ko:#dc2626; --kobg:#fee2e2; --koink:#7f1d1d; --line:#e2e8f0; --pill:#eef2ff;
  }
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
    touch-action:manipulation; overscroll-behavior-y:none;
    -webkit-user-select:none; user-select:none;
  }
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
  .btn-start{display:block;width:100%;margin-top:6px;padding:20px;font-size:22px;font-weight:800;color:#fff;
     background:linear-gradient(135deg,#4338ca,#6366f1);border:0;border-radius:16px;cursor:pointer;
     box-shadow:0 10px 24px rgba(67,56,202,.35)}
  .btn-start:active{transform:translateY(1px)}
  .warn{color:var(--ko);font-weight:700;font-size:14px;text-align:center;min-height:18px;margin-top:10px}
  .topbar{display:flex;justify-content:space-between;align-items:center;color:var(--muted);font-weight:700;font-size:14px;margin-bottom:6px}
  .progress{height:8px;background:var(--line);border-radius:999px;overflow:hidden;margin:6px 0 18px}
  .progress>i{display:block;height:100%;background:linear-gradient(90deg,var(--accent),var(--accent2));width:0;transition:width .3s}
  .word{font-size:clamp(26px,8vw,46px);font-weight:800;text-align:center;margin:26px 0 4px;line-height:1.2}
  .word .pos{display:block;font-size:13px;color:var(--muted);font-weight:700;margin-bottom:6px;text-transform:uppercase;letter-spacing:.06em}
  .think{text-align:center;color:var(--muted);font-weight:700;height:56px;display:flex;align-items:center;justify-content:center;gap:8px}
  .countNum{font-size:34px;font-weight:900;color:var(--accent);line-height:1}
  .dots i{width:8px;height:8px;background:var(--accent2);border-radius:50%;display:inline-block;margin:0 2px;animation:b 1s infinite}
  .dots i:nth-child(2){animation-delay:.2s}.dots i:nth-child(3){animation-delay:.4s}
  @keyframes b{0%,100%{opacity:.2;transform:translateY(0)}50%{opacity:1;transform:translateY(-4px)}}
  @media (prefers-reduced-motion: reduce){
    .dots i{animation:none;opacity:.6}
    .progress>i{transition:none}
    .opt,.chk label{transition:none}
  }
  .opts{display:grid;gap:12px;margin-top:14px}
  .opt{padding:16px;font-size:17px;font-weight:700;text-align:left;border:2px solid var(--line);border-radius:14px;
       background:var(--field);cursor:pointer;transition:.12s;color:var(--ink)}
  .opt:hover:not(:disabled){border-color:var(--accent2)}
  .opt:disabled{cursor:default}
  .opts.locked .opt{pointer-events:none}
  .opt.ok{background:var(--okbg);border-color:var(--ok);color:var(--okink)}
  .opt.ko{background:var(--kobg);border-color:var(--ko);color:var(--koink)}
  .streak{color:var(--accent);font-weight:800;white-space:nowrap}
  .forms{text-align:center;font-weight:700;font-size:15px;color:var(--accent);min-height:22px;margin-top:12px;padding:0 8px}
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
    <h1>Verbes irréguliers</h1>
    <p id="subtitle">Interrogation français → anglais · les 3 formes dans chaque proposition</p>
  </header>

  <!-- ============ ÉCRAN 1 : CONFIGURATION ============ -->
  <section id="screen-config">
    <div class="card">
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
        <div class="tiny" style="margin-left:0;margin-top:8px">Chaque erreur double la fréquence d'un verbe, chaque réussite la divise par deux — jusqu'à 10× moins souvent pour un verbe bien acquis.</div>
        <div class="tiny" id="progStatus" style="margin-top:8px"></div>
        <button class="btn2 hidden" id="reviseWeak" type="button">🎯 Réviser mes verbes fragiles</button>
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
      <div class="topbar"><span id="qCount">Question 1 / 20</span><span id="qStreak" class="streak"></span><span>🇫🇷→🇬🇧</span></div>
      <div class="progress"><i id="progBar"></i></div>
      <div class="word"><span class="pos">traduction</span><span id="qWord">…</span></div>
      <div class="think" id="think"><span class="countNum" id="countNum">3</span></div>
      <div class="opts hidden" id="opts"></div>
      <div class="forms" id="qForms"></div>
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
      <div class="missesTitle hidden" id="missesTitle">📝 Verbes à revoir</div>
      <ul class="misses hidden" id="missesList"></ul>
      <button class="btn2 hidden" id="reviseBtn" type="button">🎯 Réviser ces verbes</button>
      <button class="btn-start" id="againBtn" type="button">🔁 Recommencer</button>
    </div>
  </section>

  <footer>Application autonome — liste des 140 verbes irréguliers embarquée (fonctionne hors-ligne).</footer>
</div>

<script>
const DATA = __VERBS_DATA__;
const VERBS = DATA.verbes || [];

/* ---- réglages & records persistés (localStorage, 100 % local) ---- */
const SET_KEY = "engverbs.settings.v1", META_KEY = "engverbs.meta.v1";
function readJSON(k){ try{ return JSON.parse(localStorage.getItem(k)||"{}")||{}; }catch(e){ return {}; } }
let SET  = Object.assign({sound:true, theme:"auto"}, readJSON(SET_KEY));
let META = Object.assign({bestStreak:0}, readJSON(META_KEY));
function saveSet(){ try{ localStorage.setItem(SET_KEY, JSON.stringify(SET)); }catch(e){} }
function saveMeta(){ try{ localStorage.setItem(META_KEY, JSON.stringify(META)); }catch(e){} }
function applyTheme(){
  const t = (SET.theme==="light"||SET.theme==="dark") ? SET.theme : null;
  if(t) document.documentElement.setAttribute("data-theme", t);
  else  document.documentElement.removeAttribute("data-theme");
}

/* ---- utilitaires ---- */
function shuffle(a){ for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];} return a; }
function disp(v){ return v.infinitif || v.participe || ""; }           /* forme demandée (infinitif, sinon "be born", "may") */
function forms(v){ return [v.infinitif, v.preterit, v.participe].filter(Boolean).join(" — "); }
function norm(s){
  return (s||"").toLowerCase()
    .normalize("NFD").replace(/[\u0300-\u036f]/g,"")
    .replace(/\(([^)]*)\)/g," ")
    .replace(/[^a-z0-9]+/g," ")
    .replace(/\s+/g," ").trim();
}
/* mots d'une traduction française (pour écarter les distracteurs
   « également valables » : frapper/to beat vs to hit…) */
const STOP = new Set(["de","du","des","la","le","les","un","une","et","ou","a","à","au","aux","en","dans","pour","par","sur","avec","sans","se","son","sa","ses","etre","etre","se","qqch","qqn","que","qui","plus"]);
function tradWords(v){
  const out=new Set();
  for(const w of norm(v.traduction).split(" ")) if(w.length>1 && !STOP.has(w)) out.add(w);
  return out;
}
function tradOverlap(a, b){
  const wa=tradWords(a), wb=tradWords(b);
  if(!wa.size || !wb.size) return 0;
  let inter=0; for(const w of wa) if(wb.has(w)) inter++;
  return inter/Math.min(wa.size, wb.size);
}

/* ---- progression adaptative ---- */
const STORE_KEY = "engverbs.progress.v1";
function loadStats(){ try{ return JSON.parse(localStorage.getItem(STORE_KEY)||"{}")||{}; }catch(e){ return {}; } }
let STATS = loadStats();
function saveStats(){ try{ localStorage.setItem(STORE_KEY, JSON.stringify(STATS)); }catch(e){} }
function verbId(v){ return "v"+v.num; }
const W_MIN = 0.1, W_MAX = 32;
function weightOf(v){ const s=STATS[verbId(v)]; if(!s||typeof s.w!=="number") return 1; return Math.min(Math.max(s.w,W_MIN),W_MAX); }
function recordAnswer(v, ok){ const id=verbId(v); const s=STATS[id]||(STATS[id]={w:1,c:0,e:0});
  if(ok){ s.w=Math.max(W_MIN,(s.w||1)/2); s.c=(s.c||0)+1; } else { s.w=Math.min(W_MAX,(s.w||1)*2); s.e=(s.e||0)+1; }
  s.t=Date.now(); saveStats(); }
function trackedCount(){ return Object.keys(STATS).length; }
function weakCount(){ let n=0; for(const id in STATS){ if((STATS[id].w||1)>=4) n++; } return n; }
function masteredCount(){ let n=0; for(const id in STATS){ if((STATS[id].w||1)<=0.25) n++; } return n; }
function updateWeakBtn(){ const b=document.getElementById("reviseWeak"); if(!b) return;
  const n=VERBS.filter(function(v){ return weightOf(v)>=4; }).length;
  b.classList.toggle("hidden", n===0);
  if(n) b.textContent=`🎯 Réviser mes ${n} verbe(s) fragile(s)`;
}
function resetProgress(){ STATS={}; saveStats(); updateProgStatus(); updateWeakBtn(); }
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

/* ---- options : 4 réponses « 3 formes », distracteurs jamais « également valables » ---- */
function makeOptions(v){
  const correct=forms(v), base=disp(v);
  /* appartenance near/far toujours jugée sur disp (infinitif) + chevauchement FR */
  const near=shuffle(VERBS.filter(function(o){ return o.num!==v.num && disp(o)!==base && tradOverlap(o,v)<0.4; }));
  const far =shuffle(VERBS.filter(function(o){ return o.num!==v.num && disp(o)!==base && tradOverlap(o,v)>=0.4; }));
  /* puis mapping vers forms() et déduplication sur la chaîne finale */
  const seen=new Set([correct]), dist=[];
  for(const o of near.concat(far)){
    if(dist.length===3) break;
    const f=forms(o);
    if(!seen.has(f)){ seen.add(f); dist.push(f); }
  }
  if(dist.length<3){ /* compléter avec les candidats restants au besoin */
    for(const o of shuffle(VERBS.slice())){
      if(dist.length===3) break;
      if(o.num===v.num) continue;
      const f=forms(o);
      if(!seen.has(f)){ seen.add(f); dist.push(f); }
    }
  }
  const opts=shuffle([correct].concat(dist));
  return {opts:opts, correct:correct};
}

/* ---- machine à états du quiz ---- */
const screens={config:document.getElementById("screen-config"),quiz:document.getElementById("screen-quiz"),score:document.getElementById("screen-score")};
function show(name){ for(const k in screens) screens[k].classList.toggle("hidden", k!==name); window.scrollTo(0,0); }
let curTimer=null, pendingFn=null;
let countTimer=null;
function stopCount(){ if(countTimer){ clearInterval(countTimer); countTimer=null; } }
function startCount(el,n){ stopCount(); el.textContent=n; countTimer=setInterval(function(){ n--; if(n<=0){ stopCount(); } else { el.textContent=n; } }, 1000); }
function unschedule(){ stopCount(); if(curTimer){ clearTimeout(curTimer); curTimer=null; } pendingFn=null; }
function schedule(fn,ms){ unschedule(); pendingFn=fn; curTimer=setTimeout(function(){ curTimer=null; pendingFn=null; fn(); }, ms); }
function flush(){ const f=pendingFn; unschedule(); if(f) f(); }

let deck=[], idx=0, score=0, locked=false, phase="idle"; // idle | think | answer | reveal
let misses=[], streak=0, sessionBest=0;
function setHint(t){ const el=document.getElementById("tapHint"); if(el) el.textContent=t||""; }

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

function beginDeck(list){
  if(!list || list.length===0){
    const w=document.getElementById("configWarn"); if(w) w.textContent="⚠️ Aucun verbe pour cette sélection.";
    return false;
  }
  stopCount(); deck=list; idx=0; score=0; misses=[]; streak=0; sessionBest=0;
  updateStreak();
  const cw=document.getElementById("configWarn"); if(cw) cw.textContent="";
  show("quiz"); askQuestion(); return true;
}
function startQuiz(){
  const count=+(document.querySelector('input[name="count"]:checked')||{}).value||20;
  const adaptive=document.getElementById("adaptive").checked;
  let list=VERBS.slice();
  list = (adaptive && trackedCount()>0) ? weightedSample(list, count, weightOf) : shuffle(list).slice(0, count);
  beginDeck(list);
}
document.getElementById("reviseBtn").onclick=function(ev){
  ev.stopPropagation();
  if(misses.length) beginDeck(misses);
};
document.getElementById("reviseWeak").onclick=function(ev){
  ev.stopPropagation();
  const warn=document.getElementById("configWarn");
  const w=VERBS.filter(function(v){ return weightOf(v)>=4; });
  if(!w.length){ warn.textContent="⚠️ Aucun verbe fragile pour l'instant : entraîne-toi un peu !"; return; }
  beginDeck(shuffle(w));
};
function askQuestion(){
  unschedule(); locked=false; phase="think";
  const v=deck[idx];
  document.getElementById("qCount").textContent=`Question ${idx+1} / ${deck.length}`;
  document.getElementById("progBar").style.width=(100*idx/deck.length)+"%";
  document.getElementById("qWord").textContent=v.traduction;
  document.getElementById("qForms").textContent="";
  document.getElementById("feedback").textContent=""; document.getElementById("feedback").className="feedback";
  const optsBox=document.getElementById("opts"); optsBox.classList.add("hidden"); optsBox.classList.remove("locked"); optsBox.innerHTML="";
  document.getElementById("think").classList.remove("hidden");
  setHint("👆 Touche l'écran pour afficher les réponses");

  const {opts,correct}=makeOptions(v);
  const reveal=function(){
    if(phase!=="think") return;
    phase="answer"; stopCount();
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
  startCount(document.getElementById("countNum"), 3); /* APRÈS schedule : schedule() annule le compte à rebours précédent */
}
function choose(btn,txt,correct){
  if(locked || phase!=="answer") return; locked=true; phase="reveal";
  const ok=(txt===correct);
  const v=deck[idx];
  recordAnswer(v, ok); // alimente l'entraînement adaptatif
  const optsBox=document.getElementById("opts");
  const btns=[...optsBox.querySelectorAll(".opt")];
  btns.forEach(function(b){ b.disabled=true; });
  optsBox.classList.add("locked");
  const fb=document.getElementById("feedback");
  if(ok){
    btn.classList.add("ok"); fb.textContent="✅ Bien !"; fb.className="feedback good";
    score++; streak++; if(streak>sessionBest) sessionBest=streak;
    if(streak>META.bestStreak){ META.bestStreak=streak; saveMeta(); }
  }else{
    btn.classList.add("ko");
    const good=btns.find(function(b){ return b.textContent===correct; }); if(good) good.classList.add("ok");
    fb.textContent="❌ Raté !"; fb.className="feedback bad";
    document.getElementById("qForms").textContent="→ "+forms(v); // rappelle les 3 formes seulement en cas d'erreur
    streak=0;
    if(!misses.some(function(m){ return m.num===v.num; })) misses.push(v);
  }
  updateStreak();
  beep(ok);
  setHint("👆 Touche l'écran pour continuer");
  schedule(next, 3000); // 3 s d'affichage — SAUTABLE par un tap
}
function next(){ idx++; if(idx>=deck.length) finish(); else askQuestion(); }
function finish(){
  unschedule(); stopCount(); phase="idle"; setHint("");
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
  const ul=document.getElementById("missesList"),
        mt=document.getElementById("missesTitle"),
        rb=document.getElementById("reviseBtn");
  ul.innerHTML="";
  if(misses.length){
    mt.classList.remove("hidden"); ul.classList.remove("hidden"); rb.classList.remove("hidden");
    for(const m of misses.slice(0,20)){
      const li=document.createElement("li");
      const la=document.createElement("span"); la.className="la"; la.textContent=m.traduction;
      const fr=document.createElement("span"); fr.className="fr"; fr.textContent=forms(m);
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

/* ---- config ---- */
const COUNTS=[10,20,30,140];
const countList=document.getElementById("countList");
for(const c of COUNTS){
  const id="count_"+c;
  const d=document.createElement("div"); d.className="chk";
  d.innerHTML=`<input type="radio" name="count" id="${id}" value="${c}" ${c===20?"checked":""}><label for="${id}">${c===VERBS.length ? "Tous ("+c+")" : c}</label>`;
  countList.appendChild(d);
}
const soundBox=document.getElementById("sound");
soundBox.checked=!!SET.sound;
soundBox.onchange=function(){ SET.sound=soundBox.checked; saveSet(); if(SET.sound) beep(true); };
[].forEach.call(document.querySelectorAll('input[name="theme"]'), function(i){
  if(i.value===SET.theme) i.checked=true;
  i.onchange=function(){ SET.theme=i.value; saveSet(); applyTheme(); };
});
document.getElementById("startBtn").onclick=function(ev){ ev.stopPropagation(); startQuiz(); };
document.getElementById("againBtn").onclick=function(ev){ ev.stopPropagation(); unschedule(); phase="idle"; updateProgStatus(); updateWeakBtn(); show("config"); };
document.addEventListener("click", function(){
  if(screens.quiz.classList.contains("hidden")) return;
  if(phase==="think" || phase==="reveal") flush();
});
function updateProgStatus(){ const el=document.getElementById("progStatus"); if(!el) return; const t=trackedCount();
  el.textContent = t===0 ? "Aucun historique : les verbes sont tirés au hasard. Les verbes ratés seront privilégiés, les verbes réussis écartés."
    : `${t} verbe(s) suivis · ${weakCount()} fragile(s) (proposés plus souvent) · ${masteredCount()} bien acquis (proposés moins souvent).`; }
document.getElementById("resetProg").onclick=function(){ if(confirm("Effacer toute la progression ? Les verbes ne seront plus privilégiés.")) resetProgress(); };
function updateSubtitle(){ const p=document.getElementById("subtitle");
  if(p) p.textContent=`${VERBS.length} verbes · interrogation français → anglais · les 3 formes dans chaque proposition`; }
updateSubtitle(); updateProgStatus(); updateWeakBtn(); applyTheme();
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
    data = json.load(open(os.path.join(voc_dir, DICO), encoding="utf-8"))
    data_json = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    html = TEMPLATE.replace("__VERBS_DATA__", data_json)
    out = os.path.join(voc_dir, OUT)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    # Copie de publication (GitHub Pages) : english/voc/app/verbes/index.html
    app_dir = os.path.join(voc_dir, "app", "verbes")
    os.makedirs(app_dir, exist_ok=True)
    with open(os.path.join(app_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    print(f"✔ {OUT} généré ({len(html):,} octets, {len(data.get('verbes', []))} verbes) + app/verbes/index.html")
    return out


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else HERE
    build(d)
