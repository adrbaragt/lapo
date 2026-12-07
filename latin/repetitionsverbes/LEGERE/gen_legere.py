#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Génère legere1-5.pdf et reverse_legere*.pdf — fiches d'exercices de
conjugaison latine pour LEGERE.

Voix active ET passive (indicatif + subjonctif, 10 temps chacun).
Formes vérifiées le 16 nov. 2026 sur le Wiktionnaire latin (en.wiktionary.org)
et la table de conjugaison du Wiktionnaire francophone (fr.wiktionary.org).
Usage : python3 gen_legere.py [repertoire_sortie]   (défaut : repertoire du script)
Sans argument : legere1-5.pdf (direct) + reverse_legere1-8.pdf (inverse).
Avec arguments : `direct` | `reverse` | `complet` | `30_N...` | `IS_N...` |
`NF_N...` | `TF_N...` (voir comment_generer_des_fiches_dexercices.md).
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

CONJUGATIONS = {'Ind. Present': {1: ('lego', 'je'), 2: ('legis', 'tu'), 3: ('legit', 'il/elle'), 4: ('legimus', 'nous'), 5: ('legitis', 'vous'), 6: ('legunt', 'ils/elles')}, 'Ind. Imperfait': {1: ('legebam', 'je'), 2: ('legebas', 'tu'), 3: ('legebat', 'il/elle'), 4: ('legebamus', 'nous'), 5: ('legebatis', 'vous'), 6: ('legebant', 'ils/elles')}, 'Ind. Parfait': {1: ('legi', 'je'), 2: ('legisti', 'tu'), 3: ('legit', 'il/elle'), 4: ('legimus', 'nous'), 5: ('legistis', 'vous'), 6: ('legerunt / legere', 'ils/elles')}, 'Ind. Plus-que-parfait': {1: ('legeram', 'je'), 2: ('legeras', 'tu'), 3: ('legerat', 'il/elle'), 4: ('legeramus', 'nous'), 5: ('legeratis', 'vous'), 6: ('legerant', 'ils/elles')}, 'Ind. Futur simple': {1: ('legam', 'je'), 2: ('leges', 'tu'), 3: ('leget', 'il/elle'), 4: ('legemus', 'nous'), 5: ('legetis', 'vous'), 6: ('legent', 'ils/elles')}, 'Ind. Futur anterieur': {1: ('legero', 'je'), 2: ('legeris', 'tu'), 3: ('legerit', 'il/elle'), 4: ('legerimus', 'nous'), 5: ('legeritis', 'vous'), 6: ('legerint', 'ils/elles')}, 'Subj. Present': {1: ('legam', 'je'), 2: ('legas', 'tu'), 3: ('legat', 'il/elle'), 4: ('legamus', 'nous'), 5: ('legatis', 'vous'), 6: ('legant', 'ils/elles')}, 'Subj. Imperfait': {1: ('legerem', 'je'), 2: ('legeres', 'tu'), 3: ('legeret', 'il/elle'), 4: ('legeremus', 'nous'), 5: ('legeretis', 'vous'), 6: ('legerent', 'ils/elles')}, 'Subj. Parfait': {1: ('legerim', 'je'), 2: ('legeris', 'tu'), 3: ('legerit', 'il/elle'), 4: ('legerimus', 'nous'), 5: ('legeritis', 'vous'), 6: ('legerint', 'ils/elles')}, 'Subj. Plus-que-parfait': {1: ('legissem', 'je'), 2: ('legisses', 'tu'), 3: ('legisset', 'il/elle'), 4: ('legissemus', 'nous'), 5: ('legissetis', 'vous'), 6: ('legissent', 'ils/elles')}, 'Inf. Present': {0: ('legere', '—')}, 'Inf. Parfait': {0: ('legisse', '—')}, 'Inf. Futur': {0: ('lecturus, -a, -um esse', '—')}, 'Imper. Present': {2: ('lege', 'tu'), 5: ('legite', 'vous')}, 'Part. Present': {0: ('legens', '—')}, 'Part. Futur': {0: ('lecturus, -a, -um', '—')}, 'Supin. Accusatif': {0: ('lectum', '—')}, 'Ind. Present passif': {1: ('legor', 'je'), 2: ('legeris / legere', 'tu'), 3: ('legitur', 'il/elle'), 4: ('legimur', 'nous'), 5: ('legimini', 'vous'), 6: ('leguntur', 'ils/elles')}, 'Ind. Imperfait passif': {1: ('legebar', 'je'), 2: ('legebaris / legebare', 'tu'), 3: ('legebatur', 'il/elle'), 4: ('legebamur', 'nous'), 5: ('legebamini', 'vous'), 6: ('legebantur', 'ils/elles')}, 'Ind. Parfait passif': {1: ('lectus sum', 'je'), 2: ('lectus es', 'tu'), 3: ('lectus est', 'il/elle'), 4: ('lecti sumus', 'nous'), 5: ('lecti estis', 'vous'), 6: ('lecti sunt', 'ils/elles')}, 'Ind. Plus-que-parfait passif': {1: ('lectus eram', 'je'), 2: ('lectus eras', 'tu'), 3: ('lectus erat', 'il/elle'), 4: ('lecti eramus', 'nous'), 5: ('lecti eratis', 'vous'), 6: ('lecti erant', 'ils/elles')}, 'Ind. Futur simple passif': {1: ('legar', 'je'), 2: ('legeris / legere', 'tu'), 3: ('legetur', 'il/elle'), 4: ('legemur', 'nous'), 5: ('legemini', 'vous'), 6: ('legentur', 'ils/elles')}, 'Ind. Futur anterieur passif': {1: ('lectus ero', 'je'), 2: ('lectus eris', 'tu'), 3: ('lectus erit', 'il/elle'), 4: ('lecti erimus', 'nous'), 5: ('lecti eritis', 'vous'), 6: ('lecti erunt', 'ils/elles')}, 'Subj. Present passif': {1: ('legar', 'je'), 2: ('legaris / legare', 'tu'), 3: ('legatur', 'il/elle'), 4: ('legamur', 'nous'), 5: ('legamini', 'vous'), 6: ('legantur', 'ils/elles')}, 'Subj. Imperfait passif': {1: ('legerer', 'je'), 2: ('legereris / legerere', 'tu'), 3: ('legeretur', 'il/elle'), 4: ('legeremur', 'nous'), 5: ('legeremini', 'vous'), 6: ('legerentur', 'ils/elles')}, 'Subj. Parfait passif': {1: ('lectus sim', 'je'), 2: ('lectus sis', 'tu'), 3: ('lectus sit', 'il/elle'), 4: ('lecti simus', 'nous'), 5: ('lecti sitis', 'vous'), 6: ('lecti sint', 'ils/elles')}, 'Subj. Plus-que-parfait passif': {1: ('lectus essem', 'je'), 2: ('lectus esses', 'tu'), 3: ('lectus esset', 'il/elle'), 4: ('lecti essemus', 'nous'), 5: ('lecti essetis', 'vous'), 6: ('lecti essent', 'ils/elles')}, 'Inf. Present passif': {0: ('legi', '—')}, 'Inf. Parfait passif': {0: ('lectum esse', '—')}, 'Inf. Futur passif': {0: ('lectum iri', '—')}, 'Imper. Present passif': {2: ('legere', 'tu'), 5: ('legimini', 'vous')}, 'Part. Futur passif': {0: ('legendus, -a, -um', '—')}, 'Part. Parfait passif': {0: ('lectus, -a, -um', '—')}, 'Supin. Ablatif': {0: ('lectu', '—')}}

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

FR_CONJ = {'Ind. Present': {1: 'je lis', 2: 'tu lis', 3: 'il/elle lit', 4: 'nous lisons', 5: 'vous lisez', 6: 'ils lisent'}, 'Ind. Imperfait': {1: 'je lisais', 2: 'tu lisais', 3: 'il/elle lisait', 4: 'nous lisions', 5: 'vous lisiez', 6: 'ils lisaient'}, 'Ind. Parfait': {1: "j'ai lu", 2: 'tu as lu', 3: 'il/elle a lu', 4: 'nous avons lu', 5: 'vous avez lu', 6: 'ils ont lu'}, 'Ind. Plus-que-parfait': {1: "j'avais lu", 2: 'tu avais lu', 3: 'il/elle avait lu', 4: 'nous avions lu', 5: 'vous aviez lu', 6: 'ils avaient lu'}, 'Ind. Futur simple': {1: 'je lirai', 2: 'tu liras', 3: 'il/elle lira', 4: 'nous lirons', 5: 'vous lirez', 6: 'ils liront'}, 'Ind. Futur anterieur': {1: "j'aurai lu", 2: 'tu auras lu', 3: 'il/elle aura lu', 4: 'nous aurons lu', 5: 'vous aurez lu', 6: 'ils auront lu'}, 'Subj. Present': {1: 'que je lise', 2: 'que tu lises', 3: "qu'il/elle lise", 4: 'que nous lisions', 5: 'que vous lisiez', 6: "qu'ils lisent"}, 'Subj. Imperfait': {1: 'que je lusse', 2: 'que tu lusses', 3: "qu'il/elle lût", 4: 'que nous lussions', 5: 'que vous lussiez', 6: "qu'ils lussent"}, 'Subj. Parfait': {1: "que j'aie lu", 2: 'que tu aies lu', 3: "qu'il/elle ait lu", 4: 'que nous ayons lu', 5: 'que vous ayez lu', 6: "qu'ils aient lu"}, 'Subj. Plus-que-parfait': {1: "que j'eusse lu", 2: 'que tu eusses lu', 3: "qu'il/elle eût lu", 4: 'que nous eussions lu', 5: 'que vous eussiez lu', 6: "qu'ils eussent lu"}, 'Inf. Present': {0: 'lire'}, 'Inf. Parfait': {0: 'avoir lu'}, 'Inf. Futur': {0: 'devoir lire (être sur le point de lire)'}, 'Imper. Present': {2: 'lis', 5: 'lisez'}, 'Part. Present': {0: 'lisant'}, 'Part. Futur': {0: 'sur le point de lire, devant lire'}, 'Supin. Accusatif': {0: 'pour lire (but)'}, 'Ind. Present passif': {1: 'je suis lu(e)', 2: 'tu es lu(e)', 3: 'il/elle est lu(e)', 4: 'nous sommes lu(e)s', 5: 'vous êtes lu(e)s', 6: 'ils/elles sont lu(e)s'}, 'Ind. Imperfait passif': {1: "j'étais lu(e)", 2: 'tu étais lu(e)', 3: 'il/elle était lu(e)', 4: 'nous étions lu(e)s', 5: 'vous étiez lu(e)s', 6: 'ils/elles étaient lu(e)s'}, 'Ind. Parfait passif': {1: "j'ai été lu(e)", 2: 'tu as été lu(e)', 3: 'il/elle a été lu(e)', 4: 'nous avons été lu(e)s', 5: 'vous avez été lu(e)s', 6: 'ils ont été lu(e)s'}, 'Ind. Plus-que-parfait passif': {1: "j'avais été lu(e)", 2: 'tu avais été lu(e)', 3: 'il/elle avait été lu(e)', 4: 'nous avions été lu(e)s', 5: 'vous aviez été lu(e)s', 6: 'ils avaient été lu(e)s'}, 'Ind. Futur simple passif': {1: 'je serai lu(e)', 2: 'tu seras lu(e)', 3: 'il/elle sera lu(e)', 4: 'nous serons lu(e)s', 5: 'vous serez lu(e)s', 6: 'ils/elles seront lu(e)s'}, 'Ind. Futur anterieur passif': {1: "j'aurai été lu(e)", 2: 'tu auras été lu(e)', 3: 'il/elle aura été lu(e)', 4: 'nous aurons été lu(e)s', 5: 'vous aurez été lu(e)s', 6: 'ils auront été lu(e)s'}, 'Subj. Present passif': {1: 'que je sois lu(e)', 2: 'que tu sois lu(e)', 3: "qu'il/elle soit lu(e)", 4: 'que nous soyons lu(e)s', 5: 'que vous soyez lu(e)s', 6: "qu'ils/elles soient lu(e)s"}, 'Subj. Imperfait passif': {1: 'que je fusse lu(e)', 2: 'que tu fusses lu(e)', 3: "qu'il/elle fût lu(e)", 4: 'que nous fussions lu(e)s', 5: 'que vous fussiez lu(e)s', 6: "qu'ils/elles fussent lu(e)s"}, 'Subj. Parfait passif': {1: "que j'aie été lu(e)", 2: 'que tu aies été lu(e)', 3: "qu'il/elle ait été lu(e)", 4: 'que nous ayons été lu(e)s', 5: 'que vous ayez été lu(e)s', 6: "qu'ils/elles aient été lu(e)s"}, 'Subj. Plus-que-parfait passif': {1: "que j'eusse été lu(e)", 2: 'que tu eusses été lu(e)', 3: "qu'il/elle eût été lu(e)", 4: 'que nous eussions été lu(e)s', 5: 'que vous eussiez été lu(e)s', 6: "qu'ils/elles eussent été lu(e)s"}, 'Inf. Present passif': {0: 'être lu(e)'}, 'Inf. Parfait passif': {0: 'avoir été lu(e)'}, 'Inf. Futur passif': {0: 'devoir être lu(e)'}, 'Imper. Present passif': {2: 'sois lu(e)', 5: 'soyez lu(e)s'}, 'Part. Futur passif': {0: 'devant être lu(e) (gérondif)'}, 'Part. Parfait passif': {0: 'lu(e), ayant été lu(e)'}, 'Supin. Ablatif': {0: 'à être lu(e) (ex. facilis lectu)'}}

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
    OUTPUT = f"{BASE_DIR}/legere{suffix}.pdf"
    doc = SimpleDocTemplate(OUTPUT, pagesize=A4, leftMargin=2*cm, rightMargin=2*cm,
                            topMargin=1.8*cm, bottomMargin=1.8*cm)
    story = []

    # Page 1: Title + Questions 1-15
    story.append(Paragraph("<b>Exercice de conjugaison latine</b>", sty["title"]))
    story.append(Paragraph("Serie n\u00b0{}/5".format(suffix), sty["serie"]))
    story.append(Paragraph("<i>Le verbe LEGERE</i> \u2014 Indicatif, Subjonctif, Infinitif et Imp\u00e9ratif, actif et passif", sty["sub"]))
    story.append(Spacer(1, 3*mm))

    def _q(i, tense, person):
        if person == 0:
            kind = "participe" if tense.startswith("Part.") else "forme non fl\u00e9chie"
            line1 = f"{i}. <b>{tense}</b> \u2014 {kind}"
        else:
            line1 = f"{i}. {PERSON_NAME[person]} \u2014 <b>{tense}</b>"
        line2 = "&nbsp;&nbsp;<i>legere</i> : &nbsp;&nbsp;......................................................................."
        story.append(Paragraph(line1, sty["nq"]))
        story.append(Paragraph(line2, sty["nq_line"]))
        story.append(Spacer(1, 4*mm))

    for i, (tense, person) in enumerate(questions[:15], 1):
        _q(i, tense, person)

    story.append(PageBreak())

    # Page 2: Questions 16-30
    story.append(Paragraph("<i>LEGERE \u2014 suite</i>", sty["sub"]))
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
        row.append(Paragraph(f"<i>{form}</i>", sty["al"]))
        row.append(Paragraph(t, sty["af"]))
        row.append(Paragraph(PERSON_NAME[p], sty["af"]))
        t, p = right_q[idx]
        form = CONJUGATIONS[t][p][0]
        row.append(Paragraph(f"{idx+16}", sty["an"]))
        row.append(Paragraph(f"<i>{form}</i>", sty["al"]))
        row.append(Paragraph(t, sty["af"]))
        row.append(Paragraph(PERSON_NAME[p], sty["af"]))
        story.append(Table([row], colWidths=[0.7*cm, 2.8*cm, 3.0*cm, 1.2*cm,
                                              0.7*cm, 2.8*cm, 3.0*cm, 1.2*cm]))

    doc.build(story)
    print(f"  Created: legere{suffix}.pdf")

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

_PRONOUNS = {0: "\u2014", 1: "je", 2: "tu", 3: "il/elle", 4: "nous", 5: "vous", 6: "ils/elles"}
_AMBIG = {'legere': [('Ind. Present passif', 2), ('Ind. Futur simple passif', 2), ('Ind. Parfait', 6)], 'legeris': [('Ind. Present passif', 2), ('Ind. Futur simple passif', 2)]}

def _full_form_map():
    """form_map complet, y compris les confusions de surface sans macrons."""
    form_map = validate_conjugations()
    for _form, _extra in _AMBIG.items():
        for _t, _p in _extra:
            if (_t, _p, _PRONOUNS[_p]) not in form_map.get(_form, []):
                form_map.setdefault(_form, []).append((_t, _p, _PRONOUNS[_p]))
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
    du passif ("x / y") n'affichent qu'UNE variante tiree au hasard (jamais
    les deux). Une variante qui collerait avec une autre forme presente sur
    la fiche est ecartee si possible (ex. l'infinitif actif deja tire)."""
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
    OUTPUT = f"{BASE_DIR}/reverse_legere{suffix}.pdf"
    doc = SimpleDocTemplate(OUTPUT, pagesize=A4, leftMargin=2*cm, rightMargin=2*cm,
                            topMargin=1.8*cm, bottomMargin=1.8*cm)
    story = []

    # Page 1: Title + Questions 1-15 (single column)
    story.append(Paragraph("<b>Exercice de reconnaissance de formes</b>", sty["title"]))
    story.append(Paragraph("LEGERE \u2014 Ind./Subj./Inf./Imp\u00e9r., actif et passif", sty["sub"]))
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
    story.append(Paragraph("<i>LEGERE \u2014 suite</i>", sty["sub"]))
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
    print(f"  Created: reverse_legere{suffix}.pdf")

# ---------------------------------------------------------------------------
# Reverse "complet" : TOUTES les formes, avec toutes les interpretations
# ---------------------------------------------------------------------------

def generate_reverse_complete():
    """reverse_legere_complet.pdf : toutes les formes uniques, questions alphabetiques
    puis correction exhaustive (toutes les interpretations possibles)."""
    form_map = _full_form_map()
    forms = sorted(form_map.keys())
    disps = _pick_display_list(forms)
    n_q = len(forms)
    sty = _sty()
    OUTPUT = f"{BASE_DIR}/reverse_legere_complet.pdf"
    doc = SimpleDocTemplate(OUTPUT, pagesize=A4, leftMargin=1.6*cm, rightMargin=1.6*cm,
                            topMargin=1.5*cm, bottomMargin=1.5*cm)
    story = []

    # Pages de questions : 13 par page (forme + champs a completer)
    PER_PAGE = 13
    for pi in range(0, n_q, PER_PAGE):
        if pi > 0:
            story.append(Paragraph("<i>LEGERE \u2014 suite</i>", sty["sub"]))
            story.append(Spacer(1, 3*mm))
        else:
            story.append(Paragraph("<b>Exercice de reconnaissance \u2014 toutes les formes</b>", sty["title"]))
            story.append(Paragraph("LEGERE \u2014 Ind./Subj./Inf./Imp\u00e9r./Part./Supin, actif et passif", sty["sub"]))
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
    print(f"  Created: reverse_legere_complet.pdf ({n_q} formes)")

# ---------------------------------------------------------------------------
# Reverse "30_1" : Ind./Subj./Imper. seulement, 10 actives + 20 passives,
# 30 questions au hasard + correction complete sur une page separee
# ---------------------------------------------------------------------------

def _mood_ok(tense, moods=("Ind.", "Subj.", "Imper.")):
    return tense.startswith(moods)

def generate_reverse_30_1(suffix=1, moods=("Ind.", "Subj.", "Imper."), out_prefix="30_"):
    """reverse_legere_30_1.pdf : 30 formes (10 actifs / 20 passifs) tirees au
    hasard parmi indicatif + subjonctif + imperatif, correction exhaustive
    sur une page A4 separee."""
    active_forms = sorted({CONJUGATIONS[t][p][0]
                           for t in CONJUGATIONS if _mood_ok(t, moods) and "passif" not in t
                           for p in CONJUGATIONS[t]})
    passive_forms = sorted({CONJUGATIONS[t][p][0]
                            for t in CONJUGATIONS if _mood_ok(t, moods) and "passif" in t
                            for p in CONJUGATIONS[t]})
    req_a = req_p = []
    if out_prefix == "TF_":
        # Chaque fiche TF contient toujours l'imperatif (actif et passif)
        # et les infinitifs present et parfait (actif et passif).
        req_a = sorted({CONJUGATIONS[t][i][0] for t in
                        ("Imper. Present", "Inf. Present", "Inf. Parfait")
                        for i in CONJUGATIONS[t]})
        req_p = sorted({CONJUGATIONS[t][i][0] for t in
                        ("Imper. Present passif", "Inf. Present passif",
                         "Inf. Parfait passif") for i in CONJUGATIONS[t]})
    picked_a = req_a + random.sample(
        [f for f in active_forms if f not in req_a], 10 - len(req_a))
    pa = set(picked_a)
    p_pool = [f for f in passive_forms if f not in pa]
    req_p = [f for f in req_p if f in p_pool]
    picked_p = req_p + random.sample(
        [f for f in p_pool if f not in req_p], 20 - len(req_p))
    chosen = picked_a + picked_p
    random.shuffle(chosen)
    disps = _pick_display_list(chosen)
    form_map = _full_form_map()

    sty = _sty()
    OUTPUT = f"{BASE_DIR}/reverse_legere_{out_prefix}{suffix}.pdf"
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
            story.append(Paragraph("LEGERE \u2014 " + mood_names.get(tuple(moods), "Indicatif, Subjonctif")
                                   + " \u2014 10 formes actives, 20 formes passives", sty["sub"]))
        else:
            story.append(Paragraph("<i>LEGERE \u2014 suite</i>", sty["sub"]))
        story.append(Spacer(1, 3*mm))
        for j, form in enumerate(part, pi*15 + 1):
            story.append(Paragraph(f"{j}. <i>{disps[j-1]}</i>", sty["rq"]))
            story.append(Paragraph("&nbsp;&nbsp;Mode:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Temps:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Voix:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Personne:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;", sty["rq"]))
            story.append(Paragraph("&nbsp;&nbsp;Traduction : &nbsp;&nbsp;...................................................................", sty["rq"]))
            story.append(Spacer(1, 3*mm))
        story.append(PageBreak())

    # Correction complete sur une page separee : tableau 2 colonnes 15+15
    story.append(Paragraph(f"<b>Correction \u2014 reverse_legere_{out_prefix}{suffix}</b>", sty["ct"]))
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
    print(f"  Created: reverse_legere_{out_prefix}{suffix}.pdf (actives tirees: {len(picked_a)}, passives: {len(picked_p)})")

# ---------------------------------------------------------------------------
# Reverse "NF" (non fléchis) : Imperatif, Infinitif, Participe, Supin
# 8 formes actives + 7 passives (tout le pool), ordre aleatoire
# ---------------------------------------------------------------------------

NF_MOODS = ("Inf.", "Imper.", "Part.", "Supin")

def generate_reverse_nf(suffix=1):
    """reverse_legere_NF_<n>.pdf : 15 formes non personnelles (8 actives,
    7 passives — le passif *legere* est fusionne avec l'actif), questions
    en desordre sur une page, correction exhaustive sur une page separee."""
    active_forms = sorted({CONJUGATIONS[t][p][0]
                           for t in CONJUGATIONS if t.startswith(NF_MOODS) and "passif" not in t
                           for p in CONJUGATIONS[t]})
    passive_forms = sorted({CONJUGATIONS[t][p][0]
                            for t in CONJUGATIONS if t.startswith(NF_MOODS) and "passif" in t
                            for p in CONJUGATIONS[t]})
    # 'legere' (Impér. présent passif) est graphiquement identique a
    # 'legere' (Inf. présent actif) : demande une seule fois (4 analyses).
    passive_forms = [f for f in passive_forms if f not in active_forms]
    chosen = active_forms + passive_forms
    assert len(chosen) == 15, len(chosen)
    random.shuffle(chosen)
    disps = _pick_display_list(chosen)
    form_map = _full_form_map()

    sty = _sty()
    OUTPUT = f"{BASE_DIR}/reverse_legere_NF_{suffix}.pdf"
    doc = SimpleDocTemplate(OUTPUT, pagesize=A4, leftMargin=2*cm, rightMargin=2*cm,
                            topMargin=1.3*cm, bottomMargin=1.2*cm)
    story = []
    story.append(Paragraph("<b>Exercice de reconnaissance de formes</b>", sty["title"]))
    story.append(Paragraph("LEGERE \u2014 Imp\u00e9ratif, Infinitif, Participe, Supin \u2014 "
                           "8 formes actives, 7 formes passives "
                           "(*legere*, commun aux deux voix, est pose une seule fois)", sty["sub"]))
    story.append(Spacer(1, 2*mm))
    for j, form in enumerate(chosen, 1):
        story.append(Paragraph(f"{j}. <i>{disps[j-1]}</i>", sty["rq"]))
        story.append(Paragraph("&nbsp;&nbsp;Mode:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Temps:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Voix:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Fonction:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;", sty["rq"]))
        story.append(Paragraph("&nbsp;&nbsp;Traduction : &nbsp;&nbsp;...................................................................", sty["rq"]))
        story.append(Spacer(1, 2.2*mm))
    story.append(PageBreak())

    story.append(Paragraph(f"<b>Correction \u2014 reverse_legere_NF_{suffix}</b>", sty["ct"]))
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
    print(f"  Created: reverse_legere_NF_{suffix}.pdf (15 formes: 8 actives, 7 passives, legere fusionne)")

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
    elif "direct" in flags:
        for n in range(1, 6):
            generate_normal(n)
    elif "reverse" in flags:
        for n in range(1, 9):
            generate_reverse(n)
    else:
        for n in range(1, 6):
            generate_normal(n)
        for n in range(1, 9):
            generate_reverse(n)
    print("Done!")
