#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate amare*.pdf and reverse_amare*.pdf - Latin conjugation exercises for AMARE.

Voix active ET passive (indicatif + subjonctif, 10 temps chacun).
Formes passives verifiees sur le Wiktionnaire latin (amo), le 11 oct. 2026 :
  - simples : amor/amare(-ris), amabar(-ris), amabor/amabere(-ris), amer(-ris), amarer(-ris)...
  - periphrastiques : amatus, -a, -um + sum/eram/ero/sim/essem (accord du participe).
Usage : python3 gen_amare.py [repertoire_sortie]   (defaut : repertoire du script)
"""

import os
import sys
import random
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm, mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, PageBreak, HRFlowable, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.lib.colors import HexColor

# Conjugations of AMARE - (forme latine, pronom) par personne 1..6
# Les temps "passif" ont la clef se terminant par "passif".
CONJUGATIONS = {
    # --- Voix active ---
    "Ind. Present": {
        1: ("amo", "je"), 2: ("amas", "tu"), 3: ("amat", "il/elle"),
        4: ("amamus", "nous"), 5: ("amatis", "vous"), 6: ("amant", "ils/elles"),
    },
    "Ind. Imperfait": {
        1: ("amabam", "je"), 2: ("amabas", "tu"), 3: ("amabat", "il/elle"),
        4: ("amabamus", "nous"), 5: ("amabatis", "vous"), 6: ("amabant", "ils/elles"),
    },
    "Ind. Parfait": {
        1: ("amavi", "je"), 2: ("amavisti", "tu"), 3: ("amavit", "il/elle"),
        4: ("amavimus", "nous"), 5: ("amavistis", "vous"), 6: ("amaverunt", "ils/elles"),
    },
    "Ind. Plus-que-parfait": {
        1: ("amaveram", "je"), 2: ("amaveras", "tu"), 3: ("amaverat", "il/elle"),
        4: ("amaveramus", "nous"), 5: ("amaveratis", "vous"), 6: ("amaverant", "ils/elles"),
    },
    "Ind. Futur simple": {
        1: ("amabo", "je"), 2: ("amabis", "tu"), 3: ("amabit", "il/elle"),
        4: ("amabimus", "nous"), 5: ("amabitis", "vous"), 6: ("amabunt", "ils/elles"),
    },
    "Ind. Futur anterieur": {
        1: ("amavero", "je"), 2: ("amaveris", "tu"), 3: ("amaverit", "il/elle"),
        4: ("amaverimus", "nous"), 5: ("amaveritis", "vous"), 6: ("amaverint", "ils/elles"),
    },
    "Subj. Present": {
        1: ("amem", "je"), 2: ("ames", "tu"), 3: ("amet", "il/elle"),
        4: ("amemus", "nous"), 5: ("ametis", "vous"), 6: ("ament", "ils/elles"),
    },
    "Subj. Imperfait": {
        1: ("amarem", "je"), 2: ("amares", "tu"), 3: ("amaret", "il/elle"),
        4: ("amaremus", "nous"), 5: ("amaretis", "vous"), 6: ("amarent", "ils/elles"),
    },
    "Subj. Parfait": {
        1: ("amaverim", "je"), 2: ("amaveris", "tu"), 3: ("amaverit", "il/elle"),
        4: ("amaverimus", "nous"), 5: ("amaveritis", "vous"), 6: ("amaverint", "ils/elles"),
    },
    "Subj. Plus-que-parfait": {
        1: ("amavissem", "je"), 2: ("amavisses", "tu"), 3: ("amavisset", "il/elle"),
        4: ("amavissemus", "nous"), 5: ("amavissetis", "vous"), 6: ("amavissent", "ils/elles"),
    },
    "Inf. Present": {0: ("amare", "\u2014")},
    "Inf. Parfait": {0: ("amavisse", "\u2014")},
    "Inf. Futur": {0: ("amaturum esse", "\u2014")},
    "Imper. Present": {2: ("ama", "tu"), 5: ("amate", "vous")},
    "Part. Present": {0: ("amans", "\u2014")},
    "Part. Futur": {0: ("amaturus, -a, -um", "\u2014")},
    "Supin. Accusatif": {0: ("amatum", "\u2014")},
    # --- Voix passive ---
    "Ind. Present passif": {
        1: ("amor", "je"), 2: ("amaris / amare", "tu"), 3: ("amatur", "il/elle"),
        4: ("amamur", "nous"), 5: ("amamini", "vous"), 6: ("amantur", "ils/elles"),
    },
    "Ind. Imperfait passif": {
        1: ("amabar", "je"), 2: ("amabaris / amabare", "tu"), 3: ("amabatur", "il/elle"),
        4: ("amabamur", "nous"), 5: ("amabamini", "vous"), 6: ("amabantur", "ils/elles"),
    },
    "Ind. Parfait passif": {
        1: ("amatus sum", "je"), 2: ("amatus es", "tu"), 3: ("amatus est", "il/elle"),
        4: ("amati sumus", "nous"), 5: ("amati estis", "vous"), 6: ("amati sunt", "ils/elles"),
    },
    "Ind. Plus-que-parfait passif": {
        1: ("amatus eram", "je"), 2: ("amatus eras", "tu"), 3: ("amatus erat", "il/elle"),
        4: ("amati eramus", "nous"), 5: ("amati eratis", "vous"), 6: ("amati erant", "ils/elles"),
    },
    "Ind. Futur simple passif": {
        1: ("amabor", "je"), 2: ("amaberis / amabere", "tu"), 3: ("amabitur", "il/elle"),
        4: ("amabimur", "nous"), 5: ("amabimini", "vous"), 6: ("amabuntur", "ils/elles"),
    },
    "Ind. Futur anterieur passif": {
        1: ("amatus ero", "je"), 2: ("amatus eris", "tu"), 3: ("amatus erit", "il/elle"),
        4: ("amati erimus", "nous"), 5: ("amati eritis", "vous"), 6: ("amati erunt", "ils/elles"),
    },
    "Subj. Present passif": {
        1: ("amer", "je"), 2: ("ameris / amare", "tu"), 3: ("ametur", "il/elle"),
        4: ("amemur", "nous"), 5: ("amemini", "vous"), 6: ("amentur", "ils/elles"),
    },
    "Subj. Imperfait passif": {
        1: ("amarer", "je"), 2: ("amareris / amarere", "tu"), 3: ("amaretur", "il/elle"),
        4: ("amaremur", "nous"), 5: ("amaremini", "vous"), 6: ("amarentur", "ils/elles"),
    },
    "Subj. Parfait passif": {
        1: ("amatus sim", "je"), 2: ("amatus sis", "tu"), 3: ("amatus sit", "il/elle"),
        4: ("amati simus", "nous"), 5: ("amati sitis", "vous"), 6: ("amati sint", "ils/elles"),
    },
    "Subj. Plus-que-parfait passif": {
        1: ("amatus essem", "je"), 2: ("amatus esses", "tu"), 3: ("amatus esset", "il/elle"),
        4: ("amati essemus", "nous"), 5: ("amati essetis", "vous"), 6: ("amati essent", "ils/elles"),
    },
    "Inf. Present passif": {0: ("amari", "\u2014")},
    "Inf. Parfait passif": {0: ("amatum esse", "\u2014")},
    "Inf. Futur passif": {0: ("amatum iri", "\u2014")},
    "Imper. Present passif": {2: ("amare", "tu"), 5: ("amamini", "vous")},
    "Part. Futur passif": {0: ("amandus, -a, -um", "\u2014")},
    "Part. Parfait passif": {0: ("amatus, -a, -um", "\u2014")},
    "Supin. Ablatif": {0: ("amatu", "\u2014")},
}

PERSON_NAME = {0: "\u2014", 1: "1re sg", 2: "2e sg", 3: "3e sg",
               4: "1re pl", 5: "2e pl", 6: "3e pl"}

def _mode_label(tense):
    if tense.startswith("Ind."): return "Ind."
    if tense.startswith("Subj."): return "Subj."
    if tense.startswith("Inf."): return "Inf."
    if tense.startswith("Imper."): return "Imp\u00e9r."
    if tense.startswith("Part."): return "Part."
    if tense.startswith("Supin"): return "Supin"
    return "?"


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
for _a in sys.argv[1:]:
    if _a.startswith("/"):
        BASE_DIR = _a

# French translations per tense + person (full conjugation)
FR_CONJ = {
    # --- Voix active ---
    "Ind. Present": {
        1: "j'aime", 2: "tu aimes", 3: "il/elle aime",
        4: "nous aimons", 5: "vous aimez", 6: "ils/elles aiment",
    },
    "Ind. Imperfait": {
        1: "j'aimais", 2: "tu aimais", 3: "il/elle aimait",
        4: "nous aimions", 5: "vous aimiez", 6: "ils/elles aimaient",
    },
    "Ind. Parfait": {
        1: "j'ai aim\u00e9", 2: "tu as aim\u00e9", 3: "il/elle a aim\u00e9",
        4: "nous avons aim\u00e9", 5: "vous avez aim\u00e9", 6: "ils/elles ont aim\u00e9",
    },
    "Ind. Plus-que-parfait": {
        1: "j'avais aim\u00e9", 2: "tu avais aim\u00e9", 3: "il/elle avait aim\u00e9",
        4: "nous avions aim\u00e9", 5: "vous aviez aim\u00e9", 6: "ils/elles avaient aim\u00e9",
    },
    "Ind. Futur simple": {
        1: "j'aimerai", 2: "tu aimeras", 3: "il/elle aimera",
        4: "nous aimerons", 5: "vous aimerez", 6: "ils/elles aimeront",
    },
    "Ind. Futur anterieur": {
        1: "j'aurai aim\u00e9", 2: "tu auras aim\u00e9", 3: "il/elle aura aim\u00e9",
        4: "nous aurons aim\u00e9", 5: "vous aurez aim\u00e9", 6: "ils/elles auront aim\u00e9",
    },
    "Subj. Present": {
        1: "que j'aime", 2: "que tu aimes", 3: "qu'il/elle aime",
        4: "que nous aimions", 5: "que vous aimiez", 6: "qu'ils/elles aiment",
    },
    "Subj. Imperfait": {
        1: "que j'aimasse", 2: "que tu aimasses", 3: "qu'il/elle aim\u00e2t",
        4: "que nous aimassions", 5: "que vous aimassiez", 6: "qu'ils/elles aimassent",
    },
    "Subj. Parfait": {
        1: "que j'aie aim\u00e9", 2: "que tu aies aim\u00e9", 3: "qu'il/elle ait aim\u00e9",
        4: "que nous ayons aim\u00e9", 5: "que vous ayez aim\u00e9", 6: "qu'ils/elles aient aim\u00e9",
    },
    "Subj. Plus-que-parfait": {
        1: "que j'eusse aim\u00e9", 2: "que tu eusses aim\u00e9", 3: "qu'il/elle e\u00fbt aim\u00e9",
        4: "que nous eussions aim\u00e9", 5: "que vous eussiez aim\u00e9", 6: "qu'ils/elles eussent aim\u00e9",
    },
    "Inf. Present": {0: "aimer"},
    "Inf. Parfait": {0: "avoir aim\u00e9"},
    "Inf. Futur": {0: "devoir aimer (\u00eatre sur le point d'aimer)"},
    "Imper. Present": {2: "aime", 5: "aimez"},
    "Part. Present": {0: "aimant"},
    "Part. Futur": {0: "sur le point d'aimer, devant aimer"},
    "Supin. Accusatif": {0: "pour aimer (but)"},
    # --- Voix passive (accord du participe : -us/-a/-um, pluriel -i/-ae/-a) ---
    "Ind. Present passif": {
        1: "je suis aim\u00e9(e)", 2: "tu es aim\u00e9(e)", 3: "il/elle est aim\u00e9(e)",
        4: "nous sommes aim\u00e9(e)s", 5: "vous \u00eates aim\u00e9(e)s", 6: "ils/elles sont aim\u00e9(e)s",
    },
    "Ind. Imperfait passif": {
        1: "j'\u00e9tais aim\u00e9(e)", 2: "tu \u00e9tais aim\u00e9(e)", 3: "il/elle \u00e9tait aim\u00e9(e)",
        4: "nous \u00e9tions aim\u00e9(e)s", 5: "vous \u00e9tiez aim\u00e9(e)s", 6: "ils/elles \u00e9taient aim\u00e9(e)s",
    },
    "Ind. Parfait passif": {
        1: "j'ai \u00e9t\u00e9 aim\u00e9(e)", 2: "tu as \u00e9t\u00e9 aim\u00e9(e)", 3: "il/elle a \u00e9t\u00e9 aim\u00e9(e)",
        4: "nous avons \u00e9t\u00e9 aim\u00e9(e)s", 5: "vous avez \u00e9t\u00e9 aim\u00e9(e)s", 6: "ils/elles ont \u00e9t\u00e9 aim\u00e9(e)s",
    },
    "Ind. Plus-que-parfait passif": {
        1: "j'avais \u00e9t\u00e9 aim\u00e9(e)", 2: "tu avais \u00e9t\u00e9 aim\u00e9(e)", 3: "il/elle avait \u00e9t\u00e9 aim\u00e9(e)",
        4: "nous avions \u00e9t\u00e9 aim\u00e9(e)s", 5: "vous aviez \u00e9t\u00e9 aim\u00e9(e)s", 6: "ils/elles avaient \u00e9t\u00e9 aim\u00e9(e)s",
    },
    "Ind. Futur simple passif": {
        1: "je serai aim\u00e9(e)", 2: "tu seras aim\u00e9(e)", 3: "il/elle sera aim\u00e9(e)",
        4: "nous serons aim\u00e9(e)s", 5: "vous serez aim\u00e9(e)s", 6: "ils/elles seront aim\u00e9(e)s",
    },
    "Ind. Futur anterieur passif": {
        1: "j'aurai \u00e9t\u00e9 aim\u00e9(e)", 2: "tu auras \u00e9t\u00e9 aim\u00e9(e)", 3: "il/elle aura \u00e9t\u00e9 aim\u00e9(e)",
        4: "nous aurons \u00e9t\u00e9 aim\u00e9(e)s", 5: "vous aurez \u00e9t\u00e9 aim\u00e9(e)s", 6: "ils/elles auront \u00e9t\u00e9 aim\u00e9(e)s",
    },
    "Subj. Present passif": {
        1: "que je sois aim\u00e9(e)", 2: "que tu sois aim\u00e9(e)", 3: "qu'il/elle soit aim\u00e9(e)",
        4: "que nous soyons aim\u00e9(e)s", 5: "que vous soyez aim\u00e9(e)s", 6: "qu'ils/elles soient aim\u00e9(e)s",
    },
    "Subj. Imperfait passif": {
        1: "que je fusse aim\u00e9(e)", 2: "que tu fusses aim\u00e9(e)", 3: "qu'il/elle f\u00fbt aim\u00e9(e)",
        4: "que nous fussions aim\u00e9(e)s", 5: "que vous fussiez aim\u00e9(e)s", 6: "qu'ils/elles fussent aim\u00e9(e)s",
    },
    "Subj. Parfait passif": {
        1: "que j'aie \u00e9t\u00e9 aim\u00e9(e)", 2: "que tu aies \u00e9t\u00e9 aim\u00e9(e)", 3: "qu'il/elle ait \u00e9t\u00e9 aim\u00e9(e)",
        4: "que nous ayons \u00e9t\u00e9 aim\u00e9(e)s", 5: "que vous ayez \u00e9t\u00e9 aim\u00e9(e)s", 6: "qu'ils/elles aient \u00e9t\u00e9 aim\u00e9(e)s",
    },
    "Subj. Plus-que-parfait passif": {
        1: "que j'eusse \u00e9t\u00e9 aim\u00e9(e)", 2: "que tu eusses \u00e9t\u00e9 aim\u00e9(e)", 3: "qu'il/elle e\u00fbt \u00e9t\u00e9 aim\u00e9(e)",
        4: "que nous eussions \u00e9t\u00e9 aim\u00e9(e)s", 5: "que vous eussiez \u00e9t\u00e9 aim\u00e9(e)s", 6: "qu'ils/elles eussent \u00e9t\u00e9 aim\u00e9(e)s",
    },
    "Inf. Present passif": {0: "\u00eatre aim\u00e9(e)"},
    "Inf. Parfait passif": {0: "avoir \u00e9t\u00e9 aim\u00e9(e)"},
    "Inf. Futur passif": {0: "devoir \u00eatre aim\u00e9(e)"},
    "Imper. Present passif": {2: "sois aim\u00e9(e)", 5: "soyez aim\u00e9(e)s"},
    "Part. Futur passif": {0: "devant \u00eatre aim\u00e9(e) (g\u00e9rondif)"},
    "Part. Parfait passif": {0: "aim\u00e9(e), ayant \u00e9t\u00e9 aim\u00e9(e)"},
    "Supin. Ablatif": {0: "\u00e0 \u00eatre aim\u00e9(e) (ex. dignus amatu)"},
}

F_LATIN = "Times-Italic"
F_FR = "Helvetica"
F_BOLD = "Helvetica-Bold"

def _sty():
    s = getSampleStyleSheet()
    return {
        "title": ParagraphStyle("T", fontName=F_BOLD, fontSize=14, spaceAfter=2*mm, alignment=TA_CENTER),
        "sub": ParagraphStyle("S", fontName=F_FR, fontSize=9, alignment=TA_CENTER, spaceAfter=1*mm, textColor=HexColor("#555555")),
        "serie": ParagraphStyle("SR", fontName=F_FR, fontSize=8.5, alignment=TA_RIGHT, spaceAfter=6*mm, textColor=HexColor("#888888")),
        "nq": ParagraphStyle("NQ", fontName=F_FR, fontSize=10, leading=12, spaceAfter=0, leftIndent=1*cm),
        "nq_line": ParagraphStyle("NQL", fontName=F_FR, fontSize=9, leading=12, spaceAfter=0, textColor=HexColor("#999999"), leftIndent=1*cm),
        "rq": ParagraphStyle("RQ", fontName=F_FR, fontSize=9, leading=12, spaceAfter=0, leftIndent=0.5*cm),
        "ah": ParagraphStyle("AH", fontName=F_BOLD, fontSize=7, leading=8, spaceAfter=0, alignment=TA_CENTER, textColor=HexColor("#555555")),
        "an": ParagraphStyle("AN", fontName=F_FR, fontSize=7, leading=8, spaceAfter=0, alignment=TA_CENTER, textColor=HexColor("#999999")),
        "al": ParagraphStyle("AL", fontName=F_LATIN, fontSize=7.5, leading=8.5, spaceAfter=0),
        "af": ParagraphStyle("AF", fontName=F_FR, fontSize=7, leading=8, spaceAfter=0),
        "ct": ParagraphStyle("CT", fontName=F_BOLD, fontSize=12, spaceAfter=2*mm, alignment=TA_CENTER),
    }

# ---------------------------------------------------------------------------
# Normal (direct) exercise
# ---------------------------------------------------------------------------

def generate_normal(suffix):
    all_combos = [(t, p) for t, ps in CONJUGATIONS.items() for p in ps]
    questions = random.sample(all_combos, 30)
    sty = _sty()
    OUTPUT = f"{BASE_DIR}/amare{suffix}.pdf"
    doc = SimpleDocTemplate(OUTPUT, pagesize=A4, leftMargin=2*cm, rightMargin=2*cm,
                            topMargin=1.8*cm, bottomMargin=1.8*cm)
    story = []

    # Page 1: Title + Questions 1-15
    story.append(Paragraph("<b>Exercice de conjugaison latine</b>", sty["title"]))
    story.append(Paragraph("Serie n\u00b0{}/5".format(suffix), sty["serie"]))
    story.append(Paragraph("<i>Le verbe AMARE</i> \u2014 Indicatif, Subjonctif, Infinitif et Imp\u00e9ratif, actif et passif", sty["sub"]))
    story.append(Spacer(1, 3*mm))

    def _q(i, tense, person):
        if person == 0:
            kind = "participe" if tense.startswith("Part.") else "forme non fl\u00e9chie"
            line1 = f"{i}. <b>{tense}</b> \u2014 {kind}"
        else:
            line1 = f"{i}. {PERSON_NAME[person]} \u2014 <b>{tense}</b>"
        line2 = "&nbsp;&nbsp;<i>amare</i> : &nbsp;&nbsp;......................................................................."
        story.append(Paragraph(line1, sty["nq"]))
        story.append(Paragraph(line2, sty["nq_line"]))
        story.append(Spacer(1, 4*mm))

    for i, (tense, person) in enumerate(questions[:15], 1):
        _q(i, tense, person)

    story.append(PageBreak())

    # Page 2: Questions 16-30
    story.append(Paragraph("<i>AMARE \u2014 suite</i>", sty["sub"]))
    story.append(Spacer(1, 5*mm))

    for i, (tense, person) in enumerate(questions[15:], 16):
        _q(i, tense, person)

    story.append(PageBreak())

    # Page 3: Answers in 2 columns (15 + 15)
    story.append(Paragraph("<b>Correction \u2014 Serie n\u00b0{}</b>".format(suffix), sty["ct"]))
    story.append(Spacer(1, 1*mm))

    hdr = [Paragraph("N\u00b0", sty["ah"]), Paragraph("Forme", sty["ah"]),
           Paragraph("Temps", sty["ah"]), Paragraph("Pers.", sty["ah"]),
           Paragraph("N\u00b0", sty["ah"]), Paragraph("Forme", sty["ah"]),
           Paragraph("Temps", sty["ah"]), Paragraph("Pers.", sty["ah"])]
    story.append(Table([hdr], colWidths=[0.7*cm, 2.8*cm, 3.0*cm, 1.2*cm,
                                          0.7*cm, 2.8*cm, 3.0*cm, 1.2*cm]))
    story.append(HRFlowable(width="100%", thickness=0.5, color=HexColor("#dddddd"),
                            spaceAfter=1*mm, spaceBefore=0))

    left_q = questions[:15]
    right_q = questions[15:]

    for idx in range(15):
        row = []
        t, p = left_q[idx]
        form = CONJUGATIONS[t][p][0]
        row.append(Paragraph(f"{idx+1}", sty["an"]))
        row.append(Paragraph(f"<i>{disps[k]}</i>", sty["al"]))
        row.append(Paragraph(t, sty["af"]))
        row.append(Paragraph(PERSON_NAME[p], sty["af"]))
        t, p = right_q[idx]
        form = CONJUGATIONS[t][p][0]
        row.append(Paragraph(f"{idx+16}", sty["an"]))
        row.append(Paragraph(f"<i>{disps[k]}</i>", sty["al"]))
        row.append(Paragraph(t, sty["af"]))
        row.append(Paragraph(PERSON_NAME[p], sty["af"]))
        story.append(Table([row], colWidths=[0.7*cm, 2.8*cm, 3.0*cm, 1.2*cm,
                                              0.7*cm, 2.8*cm, 3.0*cm, 1.2*cm]))

    doc.build(story)
    print(f"  Created: amare{suffix}.pdf")

# ---------------------------------------------------------------------------
# Reverse exercise (reconnaissance de formes)
# ---------------------------------------------------------------------------

def validate_conjugations():
    """Validate conjugation data for internal consistency."""
    form_map = {}
    for tense, persons in CONJUGATIONS.items():
        for person in persons:
            form = CONJUGATIONS[tense][person][0]
            pronoun = CONJUGATIONS[tense][person][1]
            form_map.setdefault(form, []).append((tense, person, pronoun))

    print("  Forms total:", len(form_map))
    ambiguous = {f: opts for f, opts in form_map.items() if len(opts) > 1}
    if ambiguous:
        print("  Ambiguous forms:")
        for form, opts in sorted(ambiguous.items()):
            modes = set()
            for t, p, pron in opts:
                modes.add(_mode_label(t))
            reasons = set()
            for t, p, pron in opts:
                if len(modes) > 1:
                    reasons.add("different modes")
                if len(set(p for _, p, _ in opts)) > 1:
                    reasons.add("different persons (same tense)")
                reasons.add(f"{t} / {PERSON_NAME[p]} -> {pron}")
            print(f"    {form}: {', '.join(reasons)}")
    return form_map

def _trad(pronoun, tense, person):
    """Build French translation for given tense and person."""
    return FR_CONJ.get(tense, {}).get(person, "?")

def _full_form_map():
    """form_map complet, y compris les confusions de surface sans macrons."""
    form_map = validate_conjugations()
    # La forme nue "amare" se confond graphiquement (sans macrons) avec les
    # variantes passives amare de la 2e sg (Ind. pr\u00e9sent / Subj. pr\u00e9sent passifs).
    if "amare" in form_map:
        form_map["amare"] = form_map["amare"] + [
            ("Ind. Present passif", 2, "tu"), ("Subj. Present passif", 2, "tu")]
    return form_map

def _analyse_cells(options):
    """(cellule analyses, cellule traductions) pour la correction, <br/> si ambigu."""
    parts, trads = [], []
    for tense, person, pronoun in options:
        mode_label = _mode_label(tense)
        tense_name = tense.split(". ", 1)[1] if ". " in tense else tense
        parts.append(f"{mode_label} {tense_name} / {PERSON_NAME[person]}")
        trads.append(_trad(pronoun, tense, person))
    return "<br/>".join(parts), "<br/>".join(trads)

def _pick_display_list(chosen):
    """Forme d'affichage unique par forme canonique : les doublets de la 2e sg
    du passif ('amaris / amare', 'amabere / amaberis', 'amarere / amareris')
    n'affichent qu'UNE variante tiree au hasard (jamais les deux). Une
    variante qui collerait avec une autre forme presente sur la fiche est
    ecartee si possible (ex. 'amare' deja tir comme infinitif actif)."""
    reserve = {f for f in chosen if " / " not in f}
    disp, taken = [], set()
    for f in chosen:
        if " / " in f:
            variants = [v.strip() for v in f.split("/")]
            cand = [v for v in variants if v not in reserve and v not in taken]
            pick = random.choice(cand) if cand else random.choice(variants)
        else:
            pick = f
        disp.append(pick)
        taken.add(pick)
    return disp


def generate_reverse(suffix):
    form_map = _full_form_map()

    # Pick 30 unique forms (some may be ambiguous)
    all_forms = list(form_map.keys())
    random.shuffle(all_forms)
    chosen_forms = all_forms[:30]
    random.shuffle(chosen_forms)
    disps = _pick_display_list(chosen_forms)

    sty = _sty()
    OUTPUT = f"{BASE_DIR}/reverse_amare{suffix}.pdf"
    doc = SimpleDocTemplate(OUTPUT, pagesize=A4, leftMargin=2*cm, rightMargin=2*cm,
                            topMargin=1.8*cm, bottomMargin=1.8*cm)
    story = []

    # Page 1: Title + Questions 1-15 (single column)
    story.append(Paragraph("<b>Exercice de reconnaissance de formes</b>", sty["title"]))
    story.append(Paragraph("AMARE \u2014 Ind./Subj./Inf./Imp\u00e9r., actif et passif", sty["sub"]))
    story.append(Spacer(1, 3*mm))

    for i, form in enumerate(chosen_forms[:15], 1):
        line1 = f"{i}. <i>{disps[i-1]}</i>"
        line2 = f"&nbsp;&nbsp;Mode: &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Temps: &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Voix: &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Personne: &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"
        line3 = f"&nbsp;&nbsp;Traduction : &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;..................................................................."
        story.append(Paragraph(line1, sty["rq"]))
        story.append(Paragraph(line2, sty["rq"]))
        story.append(Paragraph(line3, sty["rq"]))
        story.append(Spacer(1, 3*mm))

    story.append(PageBreak())

    # Page 2: Questions 16-30 (single column)
    story.append(Paragraph("<i>AMARE \u2014 suite</i>", sty["sub"]))
    story.append(Spacer(1, 4*mm))

    for i, form in enumerate(chosen_forms[15:], 16):
        line1 = f"{i}. <i>{disps[i-1]}</i>"
        line2 = f"&nbsp;&nbsp;Mode: &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Temps: &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Voix: &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Personne: &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"
        line3 = f"&nbsp;&nbsp;Traduction : &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;..................................................................."
        story.append(Paragraph(line1, sty["rq"]))
        story.append(Paragraph(line2, sty["rq"]))
        story.append(Paragraph(line3, sty["rq"]))
        story.append(Spacer(1, 3*mm))

    story.append(PageBreak())

    # Page 3: Answers with all possible interpretations + translation
    story.append(Paragraph("<b>Correction \u2014 Serie n\u00b0{}</b>".format(suffix), sty["ct"]))
    story.append(Spacer(1, 0.5*mm))

    # Header
    hdr = [Paragraph("N\u00b0", sty["ah"]), Paragraph("Forme", sty["ah"]),
           Paragraph("Mode / Temps / Voix / Personne", sty["ah"]),
           Paragraph("Traduction", sty["ah"])]
    story.append(Table([hdr], colWidths=[0.5*cm, 2.2*cm, 6.8*cm, 3.8*cm]))
    story.append(HRFlowable(width="100%", thickness=0.5, color=HexColor("#dddddd"),
                            spaceAfter=1*mm, spaceBefore=0))

    for i, form in enumerate(chosen_forms, 1):
        cell_text, trad_text = _analyse_cells(form_map[form])

        story.append(Table([
            [Paragraph(f"{i}", sty["an"]),
             Paragraph(f"<i>{disps[i-1]}</i>", sty["al"]),
             Paragraph(cell_text, sty["af"]),
             Paragraph(trad_text, sty["af"])]
        ], colWidths=[0.5*cm, 2.2*cm, 6.8*cm, 3.8*cm]))
        story.append(Spacer(1, 0.3*mm))

    doc.build(story)
    print(f"  Created: reverse_amare{suffix}.pdf")

# ---------------------------------------------------------------------------
# Reverse "complet" : TOUTES les formes, avec toutes les interpretations
# ---------------------------------------------------------------------------

def generate_reverse_complete():
    """reverse_amare_complet.pdf : les 129 formes uniques, questions alphabetiques
    puis correction exhaustives (toutes les interpretations possibles)."""
    form_map = _full_form_map()
    forms = sorted(form_map.keys())
    disps = _pick_display_list(forms)
    n_q = len(forms)
    sty = _sty()
    OUTPUT = f"{BASE_DIR}/reverse_amare_complet.pdf"
    doc = SimpleDocTemplate(OUTPUT, pagesize=A4, leftMargin=1.6*cm, rightMargin=1.6*cm,
                            topMargin=1.5*cm, bottomMargin=1.5*cm)
    story = []

    # Pages de questions : 13 par page (forme + champs a completer)
    PER_PAGE = 13
    for pi in range(0, n_q, PER_PAGE):
        if pi > 0:
            story.append(Paragraph("<i>AMARE \u2014 suite</i>", sty["sub"]))
            story.append(Spacer(1, 3*mm))
        else:
            story.append(Paragraph("<b>Exercice de reconnaissance \u2014 toutes les formes</b>", sty["title"]))
            story.append(Paragraph("AMARE \u2014 Ind./Subj./Inf./Imp\u00e9r./Part./Supin, actif et passif", sty["sub"]))
            story.append(Spacer(1, 3*mm))
        for j, form in enumerate(forms[pi:pi+PER_PAGE], pi+1):
            story.append(Paragraph(f"{j}. <i>{disps[j-1]}</i>", sty["rq"]))
            story.append(Paragraph("&nbsp;&nbsp;Mode:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Temps:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Voix:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Personne:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;", sty["rq"]))
            story.append(Paragraph("&nbsp;&nbsp;Traduction : &nbsp;&nbsp;...................................................................", sty["rq"]))
            story.append(Spacer(1, 3*mm))
        story.append(PageBreak())

    # Correction : grand tableau 2 colonnes qui se replie sur plusieurs pages
    story.append(Paragraph("<b>Correction \u2014 toutes les formes</b>", sty["ct"]))
    story.append(Paragraph("Les formes ambigu\u00ebs indiquent TOUTES les analyses possibles.", sty["sub"]))
    story.append(Spacer(1, 1*mm))
    col_w = [0.55*cm, 2.5*cm, 3.95*cm, 2.3*cm]*2
    hdr = [Paragraph(x, sty["ah"]) for x in
           ["N\u00b0", "Forme", "Mode / Temps / Voix / Personne", "Traduction"]*2]
    rows = [hdr]
    half = (n_q + 1) // 2
    for i in range(half):
        row = []
        for k in (i, i + half):
            if k < n_q:
                cell_text, trad_text = _analyse_cells(form_map[forms[k]])
                row += [Paragraph(f"{k+1}", sty["an"]),
                        Paragraph(f"<i>{disps[k]}</i>", sty["al"]),
                        Paragraph(cell_text, sty["af"]),
                        Paragraph(trad_text, sty["af"])]
            else:
                row += [Paragraph("", sty["an"])]*4
        rows.append(row)
    t = Table(rows, colWidths=col_w, repeatRows=1)
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.3, HexColor("#dddddd")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    story.append(t)
    doc.build(story)
    print(f"  Created: reverse_amare_complet.pdf ({n_q} formes)")

# ---------------------------------------------------------------------------
# Reverse "30_1" : Ind./Subj./Imper. seulement, 10 actives + 20 passives,
# 30 questions au hasard + correction complete sur une page separee
# ---------------------------------------------------------------------------

def _mood_ok(tense, moods=("Ind.", "Subj.", "Imper.")):
    return tense.startswith(moods)

def generate_reverse_30_1(suffix=1, moods=("Ind.", "Subj.", "Imper."), out_prefix="30_"):
    """reverse_amare_30_1.pdf : 30 formes (10 actifs / 20 passifs) tirees au
    hasard parmi indicatif + subjonctif + imperatif, correction exhaustive
    sur une page A4 separee."""
    active_forms = sorted({CONJUGATIONS[t][p][0]
                           for t in CONJUGATIONS if _mood_ok(t, moods) and "passif" not in t
                           for p in CONJUGATIONS[t]})
    passive_forms = sorted({CONJUGATIONS[t][p][0]
                            for t in CONJUGATIONS if _mood_ok(t, moods) and "passif" in t
                            for p in CONJUGATIONS[t]})
    picked_a = random.sample(active_forms, 10)
    pa = set(picked_a)
    p_pool = [f for f in passive_forms if f not in pa]
    picked_p = random.sample(p_pool, 20)
    chosen = picked_a + picked_p
    random.shuffle(chosen)
    disps = _pick_display_list(chosen)
    form_map = _full_form_map()

    sty = _sty()
    OUTPUT = f"{BASE_DIR}/reverse_amare_{out_prefix}{suffix}.pdf"
    doc = SimpleDocTemplate(OUTPUT, pagesize=A4, leftMargin=2*cm, rightMargin=2*cm,
                            topMargin=1.5*cm, bottomMargin=1.5*cm)
    story = []

    for pi, part in enumerate((chosen[:15], chosen[15:])):
        if pi == 0:
            story.append(Paragraph("<b>Exercice de reconnaissance de formes</b>", sty["title"]))
            mood_names = {("Ind.", "Subj."): "Indicatif, Subjonctif",
                          ("Ind.", "Subj.", "Imper."): "Indicatif, Subjonctif, Imp\u00e9ratif",
                          ("Ind.", "Subj.", "Imper.", "Inf.", "Part.", "Supin"):
                              "Toutes formes (indicatif, subjonctif, imperatif, infinitif, participe, supin)"}
            story.append(Paragraph("AMARE \u2014 " + mood_names.get(tuple(moods), "Indicatif, Subjonctif")
                                   + " \u2014 10 formes actives, 20 formes passives", sty["sub"]))
        else:
            story.append(Paragraph("<i>AMARE \u2014 suite</i>", sty["sub"]))
        story.append(Spacer(1, 3*mm))
        for j, form in enumerate(part, pi*15 + 1):
            story.append(Paragraph(f"{j}. <i>{disps[j-1]}</i>", sty["rq"]))
            story.append(Paragraph("&nbsp;&nbsp;Mode:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Temps:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Voix:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Personne:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;", sty["rq"]))
            story.append(Paragraph("&nbsp;&nbsp;Traduction : &nbsp;&nbsp;...................................................................", sty["rq"]))
            story.append(Spacer(1, 3*mm))
        story.append(PageBreak())

    # Correction complete sur une page separee : tableau 2 colonnes 15+15
    story.append(Paragraph("<b>Correction \u2014 reverse_amare_30_1</b>", sty["ct"]))
    story.append(Paragraph("Toutes les analyses possibles sont indiqu\u00e9es pour les formes ambigu\u00ebs.", sty["sub"]))
    story.append(Spacer(1, 1*mm))
    col_w = [0.55*cm, 2.6*cm, 3.9*cm, 2.25*cm]*2
    hdr = [Paragraph(x, sty["ah"]) for x in
           ["N\u00b0", "Forme", "Mode / Temps / Voix / Personne", "Traduction"]*2]
    rows = [hdr]
    for i in range(15):
        row = []
        for k in (i, i+15):
            form = chosen[k]
            cell_text, trad_text = _analyse_cells(form_map.get(form, [(form, 0, "?")]))
            row += [Paragraph(f"{k+1}", sty["an"]),
                    Paragraph(f"<i>{disps[k]}</i>", sty["al"]),
                    Paragraph(cell_text, sty["af"]),
                    Paragraph(trad_text, sty["af"])]
        rows.append(row)
    t = Table(rows, colWidths=col_w, repeatRows=1)
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.3, HexColor("#dddddd")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    story.append(t)
    doc.build(story)
    print(f"  Created: reverse_amare_{out_prefix}{suffix}.pdf (actives tirees: {len(picked_a)}, passives: {len(picked_p)})")

# ---------------------------------------------------------------------------
# Reverse "NF" (non fléchis) : Imperatif, Infinitif, Participe, Supin
# 8 formes actives + 8 passives (tout le pool), ordre aleatoire
# ---------------------------------------------------------------------------

NF_MOODS = ("Inf.", "Imper.", "Part.", "Supin")

def generate_reverse_nf(suffix=1):
    """reverse_amare_NF_<n>.pdf : 15 formes non personnelles (8 actives,
    7 passives — le passif *amare* est fusionne avec l'actif), questions
    en desordre sur une page, correction exhaustive sur une page separee."""
    active_forms = sorted({CONJUGATIONS[t][p][0]
                           for t in CONJUGATIONS if t.startswith(NF_MOODS) and "passif" not in t
                           for p in CONJUGATIONS[t]})
    passive_forms = sorted({CONJUGATIONS[t][p][0]
                            for t in CONJUGATIONS if t.startswith(NF_MOODS) and "passif" in t
                            for p in CONJUGATIONS[t]})
    # 'amare' (Impér. présent passif) est graphiquement identique a
    # 'amare' (Inf. présent actif) : demande une seule fois (4 analyses).
    passive_forms = [f for f in passive_forms if f not in active_forms]
    chosen = active_forms + passive_forms
    assert len(chosen) == 15, len(chosen)
    random.shuffle(chosen)
    disps = _pick_display_list(chosen)
    form_map = _full_form_map()

    sty = _sty()
    OUTPUT = f"{BASE_DIR}/reverse_amare_NF_{suffix}.pdf"
    doc = SimpleDocTemplate(OUTPUT, pagesize=A4, leftMargin=2*cm, rightMargin=2*cm,
                            topMargin=1.3*cm, bottomMargin=1.2*cm)
    story = []
    story.append(Paragraph("<b>Exercice de reconnaissance de formes</b>", sty["title"]))
    story.append(Paragraph("AMARE \u2014 Imp\u00e9ratif, Infinitif, Participe, Supin \u2014 "
                           "8 formes actives, 7 formes passives "
                           "(*amare*, commun aux deux voix, est pose une seule fois)", sty["sub"]))
    story.append(Spacer(1, 2*mm))
    for j, form in enumerate(chosen, 1):
        story.append(Paragraph(f"{j}. <i>{disps[j-1]}</i>", sty["rq"]))
        story.append(Paragraph("&nbsp;&nbsp;Mode:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Temps:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Voix:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Fonction:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;", sty["rq"]))
        story.append(Paragraph("&nbsp;&nbsp;Traduction : &nbsp;&nbsp;...................................................................", sty["rq"]))
        story.append(Spacer(1, 2.2*mm))
    story.append(PageBreak())

    story.append(Paragraph(f"<b>Correction \u2014 reverse_amare_NF_{suffix}</b>", sty["ct"]))
    story.append(Paragraph("Toutes les analyses possibles sont indiqu\u00e9es pour les formes ambigu\u00ebs.", sty["sub"]))
    story.append(Spacer(1, 1*mm))
    col_w = [0.55*cm, 3.0*cm, 3.4*cm, 2.3*cm]*2
    hdr = [Paragraph(x, sty["ah"]) for x in
           ["N\u00b0", "Forme", "Mode / Temps / Voix", "Traduction"]*2]
    rows = [hdr]
    half = (len(chosen) + 1) // 2
    for i in range(half):
        row = []
        for k in (i, i + half):
            if k < len(chosen):
                form = chosen[k]
                cell_text, trad_text = _analyse_cells(form_map.get(form, [(form, 0, "?")]))
                row += [Paragraph(f"{k+1}", sty["an"]),
                        Paragraph(f"<i>{disps[k]}</i>", sty["al"]),
                        Paragraph(cell_text, sty["af"]),
                        Paragraph(trad_text, sty["af"])]
            else:
                row += [Paragraph("", sty["an"])]*4
        rows.append(row)
    t = Table(rows, colWidths=col_w, repeatRows=1)
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.3, HexColor("#dddddd")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    story.append(t)
    doc.build(story)
    print(f"  Created: reverse_amare_NF_{suffix}.pdf (15 formes: 8 actives, 7 passives, amare fusionne)")

# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    flags = [a for a in sys.argv[1:] if not a.startswith("/")]
    dirs = [a for a in sys.argv[1:] if a.startswith("/")]
    if dirs:
        BASE_DIR = dirs[0]
    m30 = [a for a in flags if a.startswith("30_")]
    mis = [a for a in flags if a.startswith("IS_")]
    mnf = [a for a in flags if a.startswith("NF_")]
    mtf = [a for a in flags if a.startswith("TF_")]
    if "complet" in flags:
        generate_reverse_complete()
    elif m30:
        for a in m30:
            generate_reverse_30_1(int(a.split("_", 1)[1]))
    elif mis:
        for a in mis:
            generate_reverse_30_1(int(a.split("_", 1)[1]), moods=("Ind.", "Subj."))
    elif mnf:
        for a in mnf:
            generate_reverse_nf(int(a.split("_", 1)[1]))
    elif mtf:
        for a in mtf:
            generate_reverse_30_1(int(a.split("_", 1)[1]),
                                  moods=("Ind.", "Subj.", "Imper.", "Inf.", "Part.", "Supin"),
                                  out_prefix="TF_")
    else:
        for n in range(1, 6):
            generate_normal(n)
        for n in range(1, 9):
            generate_reverse(n)
    print("Done!")
