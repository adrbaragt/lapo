# reproduce.md — Rebuilding "Test n°3 — Inéquations et équations de degré 1" (5 séries)

How to ask an AI (Hermes Agent, Claude, GPT, …) to reconstruct a set of
exercises similar to this one. Last rebuilt: 16 September 2026.
All macros/code below are copied VERBATIM from the working source file —
do not "improve" them without testing.

---

## 1. What this artifact is

A set of **5 exam series (A–E)** of a Swiss French-speaking gymnasium math
test (level 1C ≈ 2nd year of upper secondary), topic: **first-degree equations
and inequalities in ONE unknown**.

Format of the set:

- **10 pages A4**, 10pt, one single .tex: 5 statement pages (Séries A–E) +
  5 correction pages, compiled with **Tectonic** (no TeX distro on the host —
  see §5).
- Each statement page: date/title header, points table, CONSIGNES block,
  name line, then 4 numbered questions (9/4/4/3 points, total 20).
- Each correction page: full step-by-step solutions with solution sets
  `S = {…}`, interval notation, and `\xrightarrow{× 6}`-style step arrows.
- Source .tex kept next to the PDF for 15-second recompile edits.

Reference files in this directory
(`/home/hermes/nasdcsr/CTR/CI/DCSR/abarenco/default/D2c/hermes/lapo/maths/`):

| File | Role |
|------|------|
| `Test3_Inequations_nettoye.pdf` | The original single test (reference for structure & difficulty) |
| `Test3_Inequations_5_series.pdf` | First batch of 5 series (reportlab — superseded) |
| `Test3_Inequations_5_series2.tex` | **The source to start from** (LaTeX, 5 séries + 5 corrections, 198 lines) |
| `Test3_Inequations_5_series2_latex.pdf` | Compiled output |

## 2. Structure specification (per statement page)

```
Header (bundled in the \seriesheader macro):
  DATE : 16 SEPTEMBRE 2026
  MATHÉMATIQUES --- 1C
  Test n°3 --- Inéquations et équations de degré 1 --- Série <A..E>

Points table (fixed layout, in the same macro):
  Question | 1 | 2 | 3 | 4 | Total
  Points   | 9 | 4 | 4 | 3 | 20
  Points obtenus | ...

CONSIGNES block (5 short italic bullet lines, in the same macro):
  — Répondre sur une feuille annexe sur laquelle vous inscrirez votre nom et prénom.
  — Une présentation et une rédaction soignées sont exigées.
  — Seules les réponses justifiées par calculs ou raisonnements seront prises en compte.
  — La note ne comptera pas.
  — Calculatrice autorisée.

Name line (end of the macro, with \par):
  Nom et Prénom : ________________ Prénom voisin : ____________
  (peer-reading scheme: the student with the neighboring name corrects this sheet)

Question 1 (9 points) — 4 algebraic items, one \qline each:
  Intro line (end of the macro, with \par):
  "Déterminez algébriquement l'ensemble des solutions des équations et
  inéquations suivantes :"
  then \qline{1..4}:
    1.  equation (brackets, fractions, or mixed)
    2.  equation (fractions cleared with LCM arrow in correction)
    3.  inequality (strict or non-strict)
    4.  inequality or equation (mix across the series)
  Per-series design rule: at least one item with fractions (\dfrac) and at
  least one inequality; across the 5 series include at least one S = ∅
  (e.g. 6 = 7 impossible) and a variety of solution shapes (single value,
  open/closed rays, bounded interval, negative solutions, fraction solutions).

Question 2 (4 points) — ONE word problem, inline in the document:
  A concrete scenario leading to ONE first-degree equation/inequality in
  ONE unknown (CHF budget, km, L/tank, room types, pages, animals, ages,
  speed/time). All data as plain numbers. Must state precisely what to determine.

Question 3 (4 points) — express a variable in terms of the others:
  "Dans les formules suivantes, exprimez la variable indiquée en fonction
  des autres."
  a)  P = 2(a + b)        → a = …
  b)  T = 2πr            → r = …
  c)  S = ½·b·h          → b = …
  (Vary formulas across series: area A = a·b, volume V = l'·h, velocity
   v = (x₁−x₂)/t, average H = (A+B)/2, y = 3x−2, U = 8−3t, n = 2p+5 …)

Question 4 (3 points) — second word problem, lighter, inline:
  e.g. cinema tickets (32/20 CHF, 75 persons, 1′980 CHF), taxi base+per-km,
  ages (father/son), two numbers with known relation, speed 90 vs 105 km/h.

Correction page (per series):
  Header:  DATE / CORRECTION --- MATHÉMATIQUES 1C / title + Série <letter>
  \ansline per solution line:
    1. 1)–1. 4): one line each, ⇒ chains, LCM arrow for fractions
    (e.g. \xrightarrow{\;\times 6\;}), then S = {…} / interval / ∅
    2.     "Soit x <what x is> : <equation> ⇒ … ⇒ x = <value>. <sentence answer>."
    3.     a) b) c) solved formulas on ONE line separated by \qquad
    4.     as 2. (for two-unknown setups, add a short verification line)
  Every number hand-verified BEFORE the page is written.
```

## 3. Hard constraints (non-negotiable)

1. **Similar but NOT identical.** Keep the required skill (pose une équation
   du 1er degré à une inconnue et résous-la) but change the concrete scenario.
   Before generating, list the setups already used in the existing PDF(s) in
   the directory and do NOT re-use them. Already used:
   - Batch 1 (reportlab): two cities x km apart (cyclist/car),
     "on partage x CHF entre trois personnes".
   - Batch 2 (this LaTeX file): tank + 2 robinets, têtes/pattes
     lapins-poules, taxi 5 CHF + 1,50/km (38 CHF), billets cinéma
     32/20 CHF (75 pers., 1′980), location voiture forfait 300 vs
     10+0,50/km, âge père/fils (×3, +12 ans), hôtel 24 chambres
     120/180 CHF (3′480), deux nombres (diff 12, 3p vs 2g +7),
     repro 100 pages gratuites + 0,80/page (320 CHF), 90 vs 105 km/h.
   Pick FRESH scenarios of equal difficulty.
2. **Swiss/French conventions:** `′` thousands separator (`\tp`, 1′980),
   comma decimal separator in math via `{,}` (0{,}50, 1{,}50), CHF unit.
3. **Clean answers:** integer or simple-fraction solutions; realistic
   magnitudes.
4. **Every correction hand-verified** (re-derive each equation) before
   writing the page.
5. **20 points total per series** (9/4/4/3), as in the original test.
6. **One .tex, UTF-8 with real accented characters** (é, è, —); XeTeX-based
   engine handles UTF-8 natively.
7. **Every standalone label/intro line ends with `\par`** in the source
   (TeX source newlines are spaces, not line breaks) — otherwise labels glue
   onto the previous paragraph. (This was the user's main formatting complaint.)

## 4. The prompt to give the AI

Copy-paste (adapt <DATE> / destination / batch number):

```
Contexte
--------
Je prépare des évaluations de mathématiques niveau gymnasium 1C (2e année du
secondaire romand), thème : inéquations et équations du premier degré à une
inconnue. Le test de référence est Test3_Inequations_nettoye.pdf dans
<DOSSIER>. La fournée précédente est Test3_Inequations_5_series2.tex
dans le même dossier (la source de départ : reprends son format, ses macros,
sa mise en page).

Tâche
-----
Produis UNE nouvelle fournée de 5 séries d'exercices (Séries A à E) au même
niveau de difficulté, format exact :
- 10 pages A4 : 5 pages d'énoncés + 5 pages de correction, un seul .tex.
- Chacune des 4 questions d'une page d'énoncé :
  Q1 (9 pts) : 4 équations/inéquations à résoudre algébriquement, dont au
    moins une avec fractions et au moins une inéquation ;
  Q2 (4 pts) : UN problème d'énoncé menant à UNE équation ou inéquation du
    1er degré à une inconnue (scénario concret : CHF, km, L, chambres,
    pages, animaux, âges…) ;
  Q3 (4 pts) : exprimer une variable en fonction des autres dans 3 formules
    usuelles (a, b, c) ;
  Q4 (3 pts) : second problème d'énoncé, plus court (billetterie, deux
    nombres, âges, vitesse/temps…).
- Tableau de points : Q1=9, Q2=4, Q3=4, Q4=3, Total=20 + ligne "Points obtenus".
- Bloc CONSIGNES de 5 lignes (identique à la fournée précédente).
- Ligne "Nom et Prénom : … Prénom voisin : …" (correction par lecture croisée).
- Pages de correction : solutions complètes pas à pas (chaînes ⇒, fraction
  développée, flèche \xrightarrow{× PPCM} pour les équations avec fractions),
  ensemble de solutions S = {…} ou intervalle ]-∞ ; a[, réponse en phrase.

Contraintes
-----------
1. Les problèmes doivent être SIMILAIRES mais PAS IDENTIQUES aux fournées
   précédentes : même compétence exigée, scénarios différents. Liste d'abord
   les setups déjà utilisés dans les fichiers du dossier, puis choisis des
   scénarios neufs de difficulté équivalente.
2. Conventions suisses : séparateur des milliers ′ (1'980), virgule décimale
   (0,50 ; en math 0{,}50), montants en CHF.
3. Réponses "propres" : entiers ou fractions simples, ordres de grandeur
   réalistes. Sur les 5 séries, inclure au moins un item S = ∅.
4. Vérifie À LA MAIN chaque correction avant d'écrire la page de correction.
5. Formatage LaTeX (pas de reportlab) : \dfrac, amsmath, un seul fichier
   .tex UTF-8 avec vrais accents. Chaque libellé ("1. (9 points) …",
   "a) …", ligne Nom/Prénom, intro de Q3, en-tête de correction) doit
   démarrer sur sa propre ligne : termine chaque ligne de libellé par \par.
6. Compile avec Tectonic : /home/hermes/.local/bin/tectonic -X compile <fichier>.tex
   (binaire autonome ; 1er run télécharge les paquets ~60-90 s).
7. Vérifie le résultat par extraction de texte pypdf (pas de rasterizer sur
   la machine) : 10 pages, pas d'artefact "&lt;", présence des réponses clés,
   et contrôle des positions y (visitor_text) pour confirmer que chaque
   libellé est sur sa propre ligne (y diminue en descendant la page).
8. Copie le .pdf ET le .tex dans <DÉSTINATION>. Ne remplace pas les fichiers
   précédents : suffixe _latex ou _fournée<N>.

Livre-moi : le PDF final, le .tex source, la liste des setups utilisés par
série, et la liste des vérifications effectuées.
```

If the AI cannot access this machine, add: *"Les fichiers de référence ne
sont pas accessibles : voici leur structure exacte : <paste §2 + §6 here>."*

## 5. Build workflow (for the AI)

1. **Read the references.** `pymupdf` is absent; use pypdf
   (`PdfReader(...).pages[i].extract_text()`) per page. Extract the set of
   already-used scenarios — do not reuse them.
2. **Design 5 series.** Vary coefficients AND scenarios. Keep 9/4/4/3.
   Draft all corrections, then **re-derive every equation by hand**.
3. **Write the .tex** (exact preamble/macros in §6). One file, UTF-8.
4. **Compile:**
   ```bash
   cd <workdir> && timeout 280 /home/hermes/.local/bin/tectonic -X compile doc.tex
   ```
   First compile downloads TeX packages (~60-90 s); repeats ~10-15 s.
   Errors: `error: doc.tex:N: …` — read line N. Filter noise:
   `grep -vE 'nvidia|downloading'` (the `nvidia.key` WARN and `Package
   inputenc ignored with utf8 based engines` are harmless — Tectonic runs
   XeTeX).
5. **Verify with pypdf** (no pdftoppm/gs/mutool/pymupdf on this host):
   ```python
   from pypdf import PdfReader
   doc = PdfReader("out.pdf")
   assert len(doc.pages) == 10
   alltext = "\n".join(p.extract_text() for p in doc.pages)
   assert "&lt;" not in alltext
   # key answers present: "1'980", "3'480", "∅", "10 sur 10" …
   # line-position check (y DECREASES going down the page):
   def positions(page):
       items=[]
       def visit(text,cm,tm,font,size):
           t=text.strip()
           if t: items.append((t,tm[4],tm[5]))
       page.extract_text(visitor_text=visit)
       return items
   it = positions(doc.pages[0])
   # "line below" = strictly SMALLER y. Assert e.g. y("2. (4 points)") <
   # y("suivantes"), y("3. (4 points)") < y("2. (4 points)"), …
   ```
6. **Copy** `.pdf` and `.tex` to the destination; never overwrite an earlier
   batch — suffix `_latex` / `_fournée<N>`.

## 6. Preamble and macros (VERBATIM from the working file)

```latex
% !TEX program = pdflatex
% Test n°3 — Inéquations et équations de degré 1 — 2e fournée (5 séries A–E)
% Compiler avec : tectonic -X compile Test3_Inequations_5_series2.tex
\documentclass[10pt]{article}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{newtxtext,newtxmath}
\usepackage{amsmath}
\usepackage[margin=2cm]{geometry}
\usepackage{fancyhdr}

\newcommand{\tp}{$'$} % apostrophe (') pour les milliers : 1'980
\newcommand{\dts}{\dots}

\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\fancyfoot[C]{\small\thepage\ sur 10}

% ---------------------------------------------------------------------------
\newcommand{\seriesheader}[1]{%
  {\small\itshape DATE : 16 SEPTEMBRE 2026}\\[3pt]
  {\large\bfseries MATHÉMATIQUES --- 1C}\\[3pt]
  {\bfseries Test n°3 --- Inéquations et équations de degré 1 --- Série #1}\\[7pt]
  \setlength{\tabcolsep}{12pt}
  \begin{tabular}{|l|c|c|c|c|c|}
    \hline
    Question & 1 & 2 & 3 & 4 & Total \\ \hline
    Points   & 9 & 4 & 4 & 3 & 20 \\ \hline
    Points obtenus & & & & & \\ \hline
  \end{tabular}\\[8pt]
  {\small
  \textbf{CONSIGNES :}\par
  \hspace*{1.2em}---  Répondre sur une feuille annexe sur laquelle vous inscrirez votre nom et prénom.\par
  \hspace*{1.2em}---  Une présentation et une rédaction soignées sont exigées.\par
  \hspace*{1.2em}---  Seules les réponses justifiées par calculs ou raisonnements seront prises en compte.\par
  \hspace*{1.2em}---  La note ne comptera pas.\par
  \hspace*{1.2em}---  Calculatrice autorisée.\par
  }\vspace{5pt}
  Nom et Prénom : \underline{\hspace{7.2cm}}\qquad Prénom voisin : \underline{\hspace{3.2cm}}\par
  \vspace{7pt}
  \noindent\textbf{1. (9 points)}\quad Déterminez algébriquement l'ensemble des solutions des équations et inéquations suivantes :\par
  \vspace{4pt}%
}

\newcommand{\qline}[2]{\noindent #1.\hspace{1.5em} #2 \par \vspace{9pt}}

% ---------------------------------------------------------------------------
\begin{document}

% ============================ SÉRIE A ====================================
\seriesheader{A}
\qline{1}{$3(2x + 4) = 5(x - 1)$}
\qline{2}{$\dfrac{x}{4} - \dfrac{1}{3} = \dfrac{x - 3}{6}$}
\qline{3}{$8 - 5x \;> \;2 - 3x$}
\qline{4}{$2x - 3(x - 5) \;\le\; 4 + x$}
\vspace{2pt}
\noindent\textbf{2. (4 points)}\quad Un réservoir de 300~L est rempli par deux robinets : le premier laisse couler 40~L/h et le second 55~L/h. Les deux robinets sont ouverts ensemble pendant 2~h, puis le premier est fermé et le second continue seul jusqu'à ce que le réservoir soit plein. Déterminez la durée totale (en heures) pendant laquelle le second robinet a coulé.\par
\vspace{11pt}
\noindent\textbf{3. (4 points)}\quad Dans les formules suivantes, exprimez la variable indiquée en fonction des autres.\par
\vspace{4pt}
\noindent a)\hspace{1.5em} $P = 2(a + b)$ \hfill $a$ = \dts \par \vspace{6pt}
\noindent b)\hspace{1.5em} $T = 2\pi r$ \hfill $r$ = \dts \par \vspace{6pt}
\noindent c)\hspace{1.5em} $S = \dfrac{1}{2}\, b\, h$ \hfill $b$ = \dts \par \vspace{11pt}
\noindent\textbf{4. (3 points)}\quad Au cinéma, 75~personnes se présentent à la billetterie. Le billet adulte coûte 32~CHF et le billet étudiant 20~CHF. La recette totale s'élève à 1\tp980~CHF. Déterminez le nombre d'adultes et le nombre d'étudiants.
\clearpage
% (Séries B–E : même squelette, \qline{1..4} + Q2 + Q3 a/b/c + Q4 + \clearpage)
```

Correction macros (defined mid-document, right before the correction
section — legal in LaTeX) and body:

```latex
% ============================ CORRECTION =================================
\newcommand{\corrheader}[1]{%
  {\small\itshape DATE : 16 SEPTEMBRE 2026}\\[3pt]
  {\large\bfseries CORRECTION --- MATHÉMATIQUES 1C}\\[3pt]
  {\bfseries Test n°3 --- Inéquations et équations de degré 1 --- Série #1}\\[10pt]\par%
}
\newcommand{\ansline}[1]{\noindent #1 \par \vspace{6pt}}

% --- Série A ---
\corrheader{A}
\ansline{\textbf{1. 1)}\quad $3(2x+4) = 5(x-1) \Rightarrow 6x+12 = 5x-5 \Rightarrow x = -17$. \;$S = \{-17\}$}
\ansline{\textbf{1. 2)}\quad $\dfrac{x}{4} - \dfrac{1}{3} = \dfrac{x-3}{6} \;\xrightarrow{\;\times 6\;}\; 3x - 4 = x - 3 \Rightarrow 2x = 1 \Rightarrow x = \dfrac{1}{2}$. \;$S = \left\{\dfrac{1}{2}\right\}$}
\ansline{\textbf{1. 3)}\quad $8 - 5x > 2 - 3x \Rightarrow 6 > 2x \Rightarrow x < 3$. \;$S = \,]-\infty\,;3[$}
\ansline{\textbf{1. 4)}\quad $2x - 3(x-5) \le 4 + x \Rightarrow -x + 15 \le x + 4 \Rightarrow 11 \le 2x \Rightarrow x \ge \dfrac{11}{2}$. \;$S = \left[\dfrac{11}{2}\,;+\infty\right[$}
\ansline{\textbf{2.}\quad Soit $x$ la durée totale (en h) du second robinet : $\;40 \cdot 2 + 55x = 300 \Rightarrow 55x = 220 \Rightarrow x = 4$. Le second robinet a coulé pendant 4~h au total.}
\ansline{\textbf{3. a)}\quad $a = \dfrac{P}{2} - b$\qquad\textbf{b)}\quad $r = \dfrac{T}{2\pi}$\qquad\textbf{c)}\quad $b = \dfrac{2S}{h}$}
\ansline{\textbf{4.}\quad Soit $x$ le nombre d'adultes : $\;32x + 20(75 - x) = 1\tp980 \Rightarrow 12x = 480 \Rightarrow x = 40$. Il y a 40~adultes et 35~étudiants.}
\clearpage
% (Séries B–E : même squelette, \clearpage entre chaque)
```

Notation conventions used in the file: `\dfrac` (stacked fractions), `\;`
spacing around relations, `\xrightarrow{\;\times 6\;}` (LCM-clearing step),
`]-\infty\,;3[` (interval, comma → `;` separator per Swiss convention),
`S = \varnothing`, `1\tp980` (thousands `′`), `1{,}50` / `0{,}50`
(decimal comma in math mode), `\;` after `Soit $x$ … :` before the equation,
`~` non-breaking space before units (`4~h`, `22~km`, `12~ans`).

## 7. Pitfalls (each one cost a real round of debugging)

1. **Macro names must be all letters.** TeX control words stop at the first
   non-letter: `\q1line` is parsed as `\q` + literal `1line` → `Illegal
   parameter number` / `Missing \begin{document}` at the `\newcommand` line.
   Use `\qline`, `\ansline`. Digits *after* a defined control word (`\tp980`)
   are fine.
2. **Max 9 parameters per `\newcommand`** ("You already have nine
   parameters"). The working design dodges this with ONE bundled
   `\seriesheader` macro (1 param) + tiny per-item macros.
3. **Source newlines are spaces, not breaks.** End every standalone
   label/intro line with `\par` or it glues onto the previous paragraph:
   name line, Q1 intro, Q2 prose line, Q3 intro. (User complaint round 3;
   the working file has `\par` in all these spots.)
4. **`\par`, `\vspace`, `\noindent` inside macro bodies are legal** — if a
   macro definition errors, the cause is #1 or #2, not the `\par`.
5. **HTML entities.** If content is ported from a reportlab/Paragraph
   generator, `&lt;` leaks into raw math text verbatim. Plain `<`/`>` in raw
   TeX; only `&lt;`/`&gt;` inside Paragraph HTML.
6. **reportlab is the wrong tool for stacked fractions** (the original
   problem that triggered the LaTeX switch): `drawString` + guessed bar
   positions misalign; `\dfrac` is always right.
7. **Tectonic noise:** `WARN … nvidia.key … Permission denied` and `Package
   inputenc ignored with utf8 based engines` are harmless.
8. **No rasterizer on this host** (no pdftoppm/gs/mutool/pymupdf) — verify
   via pypdf text + y-coordinates, and say so to the user (they check the
   visual themselves).
9. **y-coordinates decrease going down the page** when using pypdf's
   `visitor_text`; "line below" = smaller y.
10. **NFS target is slow** (`/home/hermes/nasdcsr/…`): copy the final files
    with a single `shutil.copy`, never poll/sweep that tree.

## 8. User preferences learned through the iterations

- LaTeX formatting is expected for math content (not reportlab).
- "Similar but not identical": same skill tested, fresh concrete scenarios.
- Exercises and their first sub-question must start on a new line.
- Keep the .tex alongside the PDF so a ~15-second recompile fixes any
  follow-up correction.
- Corrections must be genuinely correct — wrong answers get noticed.

## 9. Skill to load

The Hermes agent that does this work should load the `latex-pdf-tectonic`
skill (Tectonic setup, all pitfalls from §7, verification method) and, if
the set contains non-math items, `educational-exercise-pdfs` (layout
patterns, answer-key format).
