#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Génère reverse_TOUS_TF_1..5.pdf — fiches « toutes formes » MELANGEANT les
formes des verbes des répertoires voisins (AMARE, LEGERE, DELERE, AUDIRE,
CAPERE), voix active ET passive.

Mécanique identique à la serie reverse_<VERBE>_TF (voir les docs voisins) :
30 formes par fiche — 10 actives / 20 passives — tirées parmi TOUTES les
formes (indicatif, subjonctif, infinitif, impératif, participe, supin),
correction exhaustive sur page séparée (toutes les analyses possibles des
formes ambiguës, avec le verbe et la traduction française).

Garanties par fiche : chaque verbe est représenté, avec d'office un
infinitif OU un impératif actif (au hasard, au moins 2 verbes de chaque
catégorie sur la fiche), plus un infinitif passif (présent ou parfait) et
un impératif passif. Les autres formes sont tirées au hasard.

Les formes, traductions et ambiguïtés viennent des scripts gen_<verbe>.py
des répertoires voisins (source unique de vérité : nothing is duplicated).

Usage : python3 gen_tous.py [TF_1 TF_2 TF_3 TF_4 TF_5]   (défaut : les 5)
"""
import contextlib
import importlib.util
import io
import os
import random
import sys

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm, mm
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, PageBreak,
                                Table, TableStyle)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE_DIR)
VERBS = ["AMARE", "LEGERE", "DELERE", "AUDIRE", "CAPERE"]

def _load(verb):
    path = os.path.join(ROOT, verb, f"gen_{verb.lower()}.py")
    spec = importlib.util.spec_from_file_location(f"gen_{verb.lower()}", path)
    mod = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):   #silence l'auto-validation
        spec.loader.exec_module(mod)
    return mod

MODS = {v: _load(v) for v in VERBS}
_STY = MODS[VERBS[0]]._sty()          # styles communs aux 4 gabarits

# ---------------------------------------------------------------------------
# Pools de formes et carte globale forme -> analyses (avec le verbe)
# ---------------------------------------------------------------------------

def _build():
    data, gmap = {}, {}
    for v, m in MODS.items():
        for form, opts in m._full_form_map().items():
            for t, p, pron in opts:
                gmap.setdefault(form, set()).add((v, t, p, pron))
        act = sorted({x[0] for t, ps in m.CONJUGATIONS.items()
                      if "passif" not in t for x in ps.values()})
        pas = sorted({x[0] for t, ps in m.CONJUGATIONS.items()
                      if "passif" in t for x in ps.values()})
        cat = dict(
            inf_a=[m.CONJUGATIONS[t][0][0] for t in ("Inf. Present", "Inf. Parfait")],
            imp_a=[x[0] for x in m.CONJUGATIONS["Imper. Present"].values()],
            inf_p=[m.CONJUGATIONS[t][0][0]
                   for t in ("Inf. Present passif", "Inf. Parfait passif")],
            imp_p=[x[0] for x in m.CONJUGATIONS["Imper. Present passif"].values()],
        )
        data[v] = dict(act=act, pas=pas, **cat)
    return data, {f: sorted(o) for f, o in gmap.items()}

with contextlib.redirect_stdout(io.StringIO()):   #idem : _full_form_map valide
    DATA, GMAP = _build()

def _tirage():
    """10 actives / 20 passives ; les 5 verbes sont representes sur chaque
    fiche. Cote actif : un infinitif OU un imperatif impose par verbe (au
    moins 2 verbes de chaque categorie) — le reste est tire au hasard, pour
    que les 5 fiches different vraiment. Cote passif : infinitif + imperatif
    imposes par verbe."""
    kinds = ["inf_a", "inf_a", "imp_a", "imp_a", random.choice(("inf_a", "imp_a"))]
    random.shuffle(kinds)
    picked_a, taken = [], set()
    for v, kind in zip(VERBS, kinds):              # 5 formes imposees (actif)
        cand = [f for f in DATA[v][kind] if f not in taken]
        if cand:
            f = random.choice(cand)
            picked_a.append(f)
            taken.add(f)
    free = [f for v in VERBS for f in DATA[v]["act"] if f not in taken]
    picked_a += random.sample(free, 10 - len(picked_a))
    taken.update(picked_a)

    picked_p = []                                  # 10 formes imposees (passif)
    for v in VERBS:
        for cat in ("inf_p", "imp_p"):
            cand = [f for f in DATA[v][cat] if f not in taken]  # deja pose cote actif ?
            if cand:
                f = random.choice(cand)
                picked_p.append(f)
                taken.add(f)
    pool = [f for v in VERBS for f in DATA[v]["pas"] if f not in taken]
    picked_p += random.sample(pool, 20 - len(picked_p))

    chosen = picked_a + picked_p
    assert len(chosen) == 30 == len(set(chosen))
    random.shuffle(chosen)
    return chosen

def _disps(chosen):
    """Variante unique par doublet « x / y » ; évite les collisions de surface
    (y compris entre verbes d'une même fiche)."""
    reserve = {f for f in chosen if " / " not in f}
    disp, used = [], set()
    for f in chosen:
        if " / " in f:
            variants = [x.strip() for x in f.split("/")]
            cand = [x for x in variants if x not in reserve and x not in used]
            pick = random.choice(cand) if cand else random.choice(variants)
        else:
            pick = f
        disp.append(pick)
        used.add(pick)
    return disp

def _analyse_cells(form):
    """(analyses, traductions) multi-lignes, avec le verbe pour chaque analyse."""
    parts, trads = [], []
    for v, t, p, pron in GMAP[form]:
        m = MODS[v]
        name = t.split(". ", 1)[1] if ". " in t else t
        parts.append(f"<b>{v}</b> — {m._mode_label(t)} {name} / {m.PERSON_NAME[p]}")
        trads.append(m._trad(pron, t, p))
    return "<br/>".join(parts), "<br/>".join(trads)

# ---------------------------------------------------------------------------
# Fiche reverse_TOUS_TF_<n>.pdf
# ---------------------------------------------------------------------------

def generate_tous_tf(suffix):
    chosen = _tirage()
    disps = _disps(chosen)
    sty = _STY
    OUTPUT = os.path.join(BASE_DIR, f"reverse_TOUS_TF_{suffix}.pdf")
    doc = SimpleDocTemplate(OUTPUT, pagesize=A4, leftMargin=1.5*cm, rightMargin=1.5*cm,
                            topMargin=1.5*cm, bottomMargin=1.5*cm)
    story = []
    for pi, part in enumerate((chosen[:15], chosen[15:])):
        if pi == 0:
            story.append(Paragraph("<b>Exercice de reconnaissance de formes</b>", sty["title"]))
            story.append(Paragraph("AMARE, LEGERE, DELERE, AUDIRE, CAPERE \u2014 Toutes formes "
                                   "(indicatif, subjonctif, imperatif, infinitif, participe, "
                                   "supin) \u2014 10 formes actives, 20 formes passives", sty["sub"]))
        else:
            story.append(Paragraph("<i>TOUS (AMARE, LEGERE, DELERE, AUDIRE, CAPERE) \u2014 suite</i>", sty["sub"]))
        story.append(Spacer(1, 3*mm))
        for j, form in enumerate(part, pi*15 + 1):
            story.append(Paragraph(f"{j}. <i>{disps[j-1]}</i>", sty["rq"]))
            story.append(Paragraph("&nbsp;&nbsp;Verbe:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Mode:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"
                                   " Temps:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Voix:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"
                                   " Personne:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;", sty["rq"]))
            story.append(Paragraph("&nbsp;&nbsp;Traduction : &nbsp;&nbsp;...................................................................", sty["rq"]))
            story.append(Spacer(1, 3*mm))
        story.append(PageBreak())

    story.append(Paragraph(f"<b>Correction \u2014 reverse_TOUS_TF_{suffix}</b>", sty["ct"]))
    story.append(Paragraph("Toutes les analyses possibles sont indiqu\u00e9es pour les formes "
                           "ambigu\u00ebs (au sein d'un verbe ou entre verbes).", sty["sub"]))
    story.append(Spacer(1, 1*mm))
    col_w = [0.55*cm, 2.1*cm, 1.45*cm, 3.0*cm, 1.9*cm]*2   # total 18 cm = usable
    hdr = [Paragraph(x, sty["ah"]) for x in
           ["N\u00b0", "Forme", "Verbe", "Mode / Temps / Voix / Personne", "Traduction"]*2]
    rows = [hdr]
    for i in range(15):
        row = []
        for k in (i, i+15):
            form = chosen[k]
            cell_text, trad_text = _analyse_cells(form)
            verbes = "<br/>".join(sorted({v for v, *_ in GMAP[form]}))
            row += [Paragraph(f"{k+1}", sty["an"]),
                    Paragraph(f"<i>{disps[k]}</i>", sty["al"]),
                    Paragraph(verbes, sty["af"]),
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
    print(f"  Created: reverse_TOUS_TF_{suffix}.pdf (actives tirees: 10, passives: 20)")

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("/")]
    dirs = [a for a in sys.argv[1:] if a.startswith("/")]
    if dirs:
        BASE_DIR = dirs[0]
    nums = [int(a.split("_", 1)[1]) for a in args] if args else [1, 2, 3, 4, 5]
    for n in nums:
        generate_tous_tf(n)
    print("Done!")
