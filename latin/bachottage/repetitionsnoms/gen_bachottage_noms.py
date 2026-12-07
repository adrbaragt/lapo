#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Génère des fiches de révision de déclinaison — NOMS seulement —
dans le même esprit que repetitionsomnis/ et repetitionsverbes/,
et que gen_bachottage.py (version tous lemmes) du répertoire bachottage/.

Deux types de fiches, chacune sur 2 pages A4 :
  Page 1 : 30 questions en 2 colonnes de 15, réparties sur toute la hauteur
  Page 2 : la correction des 30 questions (tableau unique sur une page)

Type "direct"   : on donne le nom (lemme) + le cas + le nombre ;
                  l'étudiant écrit la forme.
    ex.  "rosa — accusatif, singulier"  ->  "rosam"
         "dies — génitif, pluriel"      ->  "dierum"

Type "reverse" : on donne une forme de nom ; l'étudiant donne le mot
                  (lemme), le cas et le nombre.
    ex.  "rosam"  ->  "rosa — accusatif, singulier"
         "domus"  ->  "domus — nom./voc. sg. + nom. pl. + acc. pl."
                  (toutes les possibilités, sans genre : ce sont des noms)

Corpus : les 14 noms du bachottage (rosa, puer, manus, mare, vir, dies,
corpus, urbs, domus, vis, templum, civis, consul, ager), formes SANS
macrons, toutes les variantes incluses quand une forme en admet plusieurs.

Usage:
    python3 gen_bachottage_noms.py               # direct + reverse, séries 1-5
    python3 gen_bachottage_noms.py --direct      # direct seulement
    python3 gen_bachottage_noms.py --reverse 1 2 # reverse, séries 1 et 2
    python3 gen_bachottage_noms.py --all 1       # les deux, série 1 seulement
    python3 gen_bachottage_noms.py --all --names templum domus rosa consul civis
"""

import argparse
import glob
import os
import random
import unicodedata

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.colors import HexColor
from reportlab.pdfgen import canvas
from pypdf import PdfReader, PdfWriter

OUTPUT_DIR = "/home/hermes/nasdcsr/CTR/CI/DCSR/abarenco/default/D2c/hermes/lapo/latin/bachottage/repetitionsnoms"
OUT_DIR = OUTPUT_DIR  # surchargeable via --out
FNAME_PREFIX = ""      # préfixe fichier (--tag), ex. 'lot1_'

# ─────────────────────────────────────────────────────────────────────
# Données de déclinaison des 15 noms — v6 (source de vérité : fill_v7.py /
# bachottage_rempli_v6.pdf ; mêmes tuples (radical, terminaison) que
# gen_bachottage.py ; macrons retirés à l'affichage).
#   NOUNS : 6 lignes (N V AC G D AB), chaque ligne {"sg": [...], "pl": [...]}
#   Cellule None = forme inexistante (vis gén./dat. sg.).
# ─────────────────────────────────────────────────────────────────────
def strip_d(s):
    s = unicodedata.normalize("NFD", s)
    return "".join(c for c in s if not unicodedata.combining(c))


def noun(nsg, npl, vsg=None, vpl=None, acsg=None, acpl=None,
         gsg=None, gpl=None, dsg=None, dpl=None, absg=None, abpl=None):
    if vsg is None: vsg = nsg
    if vpl is None: vpl = npl
    if acsg is None: acsg = nsg
    if acpl is None: acpl = npl
    return [{"sg":nsg,"pl":npl},{"sg":vsg,"pl":vpl},{"sg":acsg,"pl":acpl},
            {"sg":gsg,"pl":gpl},{"sg":dsg,"pl":dpl},{"sg":absg,"pl":abpl}]

def adj(nsg, vsg, acsg, gsg, dsg, absg, npl, vpl, acpl, gpl, dpl, abpl):
    def n3(x):
        x = list(x)
        if len(x) == 2: x = [x[0], x[1], x[0]]
        return x
    rows = []
    for row in (nsg, vsg, acsg, gsg, dsg, absg, npl, vpl, acpl, gpl, dpl, abpl):
        r = n3(row)
        rows.append({"m": r[0], "f": r[1], "n": r[2]})
    return rows

# ─── Noms (2 colonnes sg/pl) ────────────────────────────────────────────────
NOUNS = {
 'rosa': [
   {"sg": [('ros', 'a')], "pl": [('ros', 'ae')]},
   {"sg": [('ros', 'a')], "pl": [('ros', 'ae')]},
   {"sg": [('ros', 'am')], "pl": [('ros', 'as')]},
   {"sg": [('ros', 'ae')], "pl": [('ros', 'arum')]},
   {"sg": [('ros', 'ae')], "pl": [('ros', 'is')]},
   {"sg": [('ros', 'a')], "pl": [('ros', 'is')]},
 ],

 'puer': [
   {"sg": [('puer', '')], "pl": [('puer', 'i')]},
   {"sg": [('puer', '')], "pl": [('puer', 'i')]},
   {"sg": [('puer', 'um')], "pl": [('puer', 'os')]},
   {"sg": [('puer', 'i')], "pl": [('puer', 'orum')]},
   {"sg": [('puer', 'o')], "pl": [('puer', 'is')]},
   {"sg": [('puer', 'o')], "pl": [('puer', 'is')]},
 ],

 'manus': [
   {"sg": [('man', 'us')], "pl": [('man', 'us')]},
   {"sg": [('man', 'us')], "pl": [('man', 'us')]},
   {"sg": [('man', 'um')], "pl": [('man', 'us')]},
   {"sg": [('man', 'us')], "pl": [('man', 'uum')]},
   {"sg": [('man', 'ui')], "pl": [('man', 'ibus')]},
   {"sg": [('man', 'u')], "pl": [('man', 'ibus')]},
 ],

 'mare': [
   {"sg": [('mar', 'e')], "pl": [('mar', 'ia')]},
   {"sg": [('mar', 'e')], "pl": [('mar', 'ia')]},
   {"sg": [('mar', 'e')], "pl": [('mar', 'ia')]},
   {"sg": [('mar', 'is')], "pl": [('mar', 'ium')]},
   {"sg": [('mar', 'i')], "pl": [('mar', 'ibus')]},
   {"sg": [('mar', 'i')], "pl": [('mar', 'ibus')]},
 ],

 'vir': [
   {"sg": [('vir', '')], "pl": [('vir', 'i')]},
   {"sg": [('vir', '')], "pl": [('vir', 'i')]},
   {"sg": [('vir', 'um')], "pl": [('vir', 'os')]},
   {"sg": [('vir', 'i')], "pl": [('vir', 'orum')]},
   {"sg": [('vir', 'o')], "pl": [('vir', 'is')]},
   {"sg": [('vir', 'o')], "pl": [('vir', 'is')]},
 ],

 'dies': [
   {"sg": [('di', 'es')], "pl": [('di', 'es')]},
   {"sg": [('di', 'es')], "pl": [('di', 'es')]},
   {"sg": [('di', 'em')], "pl": [('di', 'es')]},
   {"sg": [('di', 'ei')], "pl": [('di', 'erum')]},
   {"sg": [('di', 'ei')], "pl": [('di', 'ebus')]},
   {"sg": [('di', 'e')], "pl": [('di', 'ebus')]},
 ],

 'corpus': [
   {"sg": [('corp', 'us')], "pl": [('corpor', 'a')]},
   {"sg": [('corp', 'us')], "pl": [('corpor', 'a')]},
   {"sg": [('corp', 'us')], "pl": [('corpor', 'a')]},
   {"sg": [('corpor', 'is')], "pl": [('corpor', 'um')]},
   {"sg": [('corpor', 'i')], "pl": [('corpor', 'ibus')]},
   {"sg": [('corpor', 'e')], "pl": [('corpor', 'ibus')]},
 ],

 'urbs': [
   {"sg": [('urb', 's')], "pl": [('urb', 'es')]},
   {"sg": [('urb', 's')], "pl": [('urb', 'es')]},
   {"sg": [('urb', 'em')], "pl": [('urb', 'es')]},
   {"sg": [('urb', 'is')], "pl": [('urb', 'ium')]},
   {"sg": [('urb', 'i')], "pl": [('urb', 'ibus')]},
   {"sg": [('urb', 'e')], "pl": [('urb', 'ibus')]},
 ],

 'domus': [
   {"sg": [('dom', 'us')], "pl": [('dom', 'us')]},
   {"sg": [('dom', 'us')], "pl": [('dom', 'us')]},
   {"sg": [('dom', 'um')], "pl": [('dom', 'os')]},
   {"sg": [('dom', 'us')], "pl": [('dom', 'uum')]},
   {"sg": [('dom', 'ui')], "pl": [('dom', 'ibus')]},
   {"sg": [('dom', 'u')], "pl": [('dom', 'ibus')]},
 ],

 'vis': [
   {"sg": [('vi', 's')], "pl": [('vir', 'es')]},
   {"sg": None, "pl": [('vir', 'es')]},
   {"sg": [('vis', '')], "pl": [('vir', 'es')]},
   {"sg": None, "pl": [('viri', 'um')]},
   {"sg": None, "pl": [('viri', 'bus')]},
   {"sg": [('vi', '')], "pl": [('viri', 'bus')]},
 ],   # v7 : pluriel restauré ; voc. sg. et "vim" absents

 'templum': [
   {"sg": [('templ', 'um')], "pl": [('templ', 'a')]},
   {"sg": [('templ', 'um')], "pl": [('templ', 'a')]},
   {"sg": [('templ', 'um')], "pl": [('templ', 'a')]},
   {"sg": [('templ', 'i')], "pl": [('templ', 'orum')]},
   {"sg": [('templ', 'o')], "pl": [('templ', 'is')]},
   {"sg": [('templ', 'o')], "pl": [('templ', 'is')]},
 ],

 'civis': [
   {"sg": [('civ', 'is')], "pl": [('civ', 'es')]},
   {"sg": [('civ', 'is')], "pl": [('civ', 'es')]},
   {"sg": [('civ', 'em')], "pl": [('civ', 'es')]},
   {"sg": [('civ', 'is')], "pl": [('civ', 'ium')]},
   {"sg": [('civ', 'i')], "pl": [('civ', 'ibus')]},
   {"sg": [('civ', 'e'), ('civ', 'i')], "pl": [('civ', 'ibus')]},
 ],

 'consul': [
   {"sg": [('consul', '')], "pl": [('consul', 'es')]},
   {"sg": [('consul', '')], "pl": [('consul', 'es')]},
   {"sg": [('consule', 'm')], "pl": [('consul', 'es')]},
   {"sg": [('consul', 'is')], "pl": [('consul', 'um')]},
   {"sg": [('consul', 'i')], "pl": [('consul', 'ibus')]},
   {"sg": [('consule', '')], "pl": [('consul', 'ibus')]},
 ],

 'dominus': [
   {"sg": [('domin', 'us')], "pl": [('domin', 'i')]},
   {"sg": [('domin', 'e')], "pl": [('domin', 'i')]},
   {"sg": [('domin', 'um')], "pl": [('domin', 'os')]},
   {"sg": [('domin', 'i')], "pl": [('domin', 'orum')]},
   {"sg": [('domin', 'o')], "pl": [('domin', 'is')]},
   {"sg": [('domin', 'o')], "pl": [('domin', 'is')]},
 ],   # 2e décl. masc., hors corpus bachottage (ajout, vérifié 3 sources)

 'ager': [
   {"sg": [('ag', 'er')], "pl": [('agr', 'i')]},
   {"sg": [('ag', 'er')], "pl": [('agr', 'i')]},
   {"sg": [('agr', 'um')], "pl": [('agr', 'os')]},
   {"sg": [('agr', 'i')], "pl": [('agr', 'orum')]},
   {"sg": [('agr', 'o')], "pl": [('agr', 'is')]},
   {"sg": [('agr', 'o')], "pl": [('agr', 'is')]},
 ]
}

CASES = ["nominatif", "vocatif", "accusatif", "génitif", "datif", "ablatif"]
CASE_SHORT = {"nominatif": "nom.", "vocatif": "voc.", "accusatif": "acc.",
              "génitif": "gén.", "datif": "dat.", "ablatif": "abl."}
NUMBERS = ["singulier", "pluriel"]
NUM_SHORT = {"singulier": "sg.", "pluriel": "pl."}

NOUN_NAMES = list(NOUNS.keys())
NAME_SUBSET = None  # None = tous les noms ; sinon sous-ensemble de lemmes
SUBSET_TAG = ""     # suffixe de nom de fichier quand sous-ensemble


def cell_forms(cell):
    """liste de (radical, terminaison) -> formes complètes (sans macrons, dédupliquées).
    Une cellule vide (None/[]) = forme inexistante."""
    out = []
    if not cell:
        return out
    for a, b in cell:
        f = strip_d(a + b)
        if f not in out:
            out.append(f)
    return out


# ── Pools de questions ────────────────────────────────────────────────

def build_direct_pool(names=None):
    """(lemme, case_idx, num_idx) — noms seulement, pas de genre.
    names=None : tous les noms ; sinon sous-ensemble."""
    names = names or NOUN_NAMES
    pool = []
    for name in names:
        for ci in range(6):
            for numi in range(2):
                # v6 : on exclut les cellules sans forme (ex. vis pluriel
                # supprimé, vocatif/gén./dat. sg. de vis absents)
                if cell_forms(NOUNS[name][ci]["sg" if numi == 0 else "pl"]):
                    pool.append((name, ci, numi))
    return pool


DIRECT_POOL = build_direct_pool()


def direct_answer(combo):
    name, ci, numi = combo
    return ", ".join(cell_forms(NOUNS[name][ci]["sg" if numi == 0 else "pl"]))


def build_reverse_pool(names=None):
    """forme -> liste d'analyses (lemme, case_idx, num_idx).
    names=None : tous les noms ; sinon sous-ensemble."""
    names = names or NOUN_NAMES
    map_ = {}
    for name in names:
        for ci in range(6):
            for numi in range(2):
                for form in cell_forms(NOUNS[name][ci]["sg" if numi == 0 else "pl"]):
                    map_.setdefault(form, []).append((name, ci, numi))
    return map_


REVERSE_MAP = build_reverse_pool()


def reverse_answer(form):
    """texte multi-lignes : lemme — cas sg./pl. (toutes les possibilités)."""
    analyses = REVERSE_MAP[form]
    keyf = lambda a: (a[0], a[2], a[1])
    lines = []
    for name, ci, numi in sorted(analyses, key=keyf):
        lines.append("%s %s %s" % (name, CASE_SHORT[CASES[ci]], NUM_SHORT[NUMBERS[numi]]))
    return "<br/>".join(lines)


def direct_question_text(combo):
    name, ci, numi = combo
    return name.lower(), ", ".join([CASES[ci], NUMBERS[numi]])


# ── Génération des questions ──────────────────────────────────────────

def build_direct_questions(rng, count=30):
    pool = DIRECT_POOL[:]
    rng.shuffle(pool)
    return pool[:count]


def build_reverse_questions(rng, count=30):
    """30 formes de noms distinctes (mélangées dans le pool global)."""
    forms = list(REVERSE_MAP.keys())
    return rng.sample(forms, count)


# ── Page 1 : Canvas (questions) ───────────────────────────────────────
# Origine PDF en bas-gauche, y croît vers le haut.

def page1_header(c, pw, ph, tm, title, subtitle, instruction):
    if NAME_SUBSET:
        subtitle = subtitle + " — noms : " + ", ".join(NAME_SUBSET)
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(pw / 2.0, ph - tm + 12, title)
    c.setFont("Helvetica", 9.5)
    c.setFillColor(HexColor("#555555"))
    c.drawCentredString(pw / 2.0, ph - tm - 7, subtitle)
    c.setFont("Helvetica-Oblique", 8)
    c.setFillColor(HexColor("#666666"))
    c.drawCentredString(pw / 2.0, ph - tm - 21, instruction)
    c.setFillColor(HexColor("#000000"))


def draw_direct_page1(c, questions):
    pw, ph = A4
    lm = 2 * cm
    tm = 1.8 * cm
    bm = 1.8 * cm
    gap = 1 * cm
    col_w = (pw - 2 * lm - gap) / 2.0
    x_left = lm
    x_right = lm + col_w + gap

    page1_header(c, pw, ph, tm,
                 "Exercice de déclinaisons — noms",
                 "Lemme, cas et nombre donnés : écrivez la forme",
                 "Toutes les variantes possibles sont attendues quand il y en a plusieurs.")

    q_top = ph - tm - 34
    q_bot = bm
    q_h = (q_top - q_bot) / 15.0

    for i in range(15):
        y = q_top - q_h * (i + 0.5)
        draw_one_direct(c, x_left, y, i + 1, questions[i])
        draw_one_direct(c, x_right, y, i + 16, questions[i + 15])


def draw_one_direct(c, x, y, num, combo):
    name, desc = direct_question_text(combo)
    c.setFont("Helvetica", 10)
    numw = c.stringWidth("%d.  " % num, "Helvetica", 10)
    c.drawString(x, y + 13, "%d." % num)
    c.setFont("Times-Bold", 11.5)
    c.drawString(x + numw, y + 13, name)
    name_w = c.stringWidth(name, "Times-Bold", 11.5)
    c.setFont("Helvetica", 10)
    c.drawString(x + numw + name_w + 5, y + 13, "— " + desc)
    c.setLineWidth(0.5)
    c.setStrokeColor(HexColor("#bbbbbb"))
    c.line(x + 8, y - 14, x + 8 + 215, y - 14)
    c.setFillColor(HexColor("#000000"))


def draw_reverse_page1(c, questions):
    pw, ph = A4
    lm = 2 * cm
    tm = 1.8 * cm
    bm = 1.8 * cm
    gap = 1 * cm
    col_w = (pw - 2 * lm - gap) / 2.0
    x_left = lm
    x_right = lm + col_w + gap

    page1_header(c, pw, ph, tm,
                 "Exercice de reconnaissance de formes — noms, inverse",
                 "Forme donnée : donnez le mot, le cas et le nombre",
                 "Indiquez TOUTES les possibilités lorsqu'une forme est ambiguë.")

    q_top = ph - tm - 34
    q_bot = bm
    q_h = (q_top - q_bot) / 15.0

    for i in range(15):
        y = q_top - q_h * (i + 0.5)
        draw_one_reverse(c, x_left, y, i + 1, questions[i])
        draw_one_reverse(c, x_right, y, i + 16, questions[i + 15])


def draw_one_reverse(c, x, y, num, form):
    c.setFont("Times-Italic", 13)
    c.drawString(x, y + 13, "%d. %s" % (num, form))
    c.setLineWidth(0.5)
    c.setStrokeColor(HexColor("#bbbbbb"))
    c.line(x + 8, y - 14, x + 8 + 215, y - 14)
    c.setFillColor(HexColor("#000000"))



# ── Page 2 : correction (tableau unique, 30 entrées) ──────────────────

def make_answer_styles(scale=1.0):
    fs = 8 * scale
    ld = 10 * scale
    return {
        "title": ParagraphStyle("T", fontName="Helvetica-Bold", fontSize=14,
                                spaceAfter=0, alignment=TA_CENTER),
        "subtitle": ParagraphStyle("ST", fontName="Helvetica", fontSize=9.5,
                                   spaceAfter=2 * 0.35 * cm, alignment=TA_CENTER,
                                   textColor=HexColor("#555555")),
        "a": ParagraphStyle("A", fontName="Helvetica", fontSize=fs,
                            leading=ld, spaceAfter=0, spaceBefore=0),
        "a_bold": ParagraphStyle("AB", fontName="Helvetica-Bold", fontSize=fs,
                                 leading=ld, spaceAfter=0, spaceBefore=0),
        "a_num": ParagraphStyle("AN", fontName="Helvetica-Bold", fontSize=fs,
                                leading=ld, spaceAfter=0, spaceBefore=0),
        "a_header": ParagraphStyle("AH", fontName="Helvetica-Bold", fontSize=fs,
                                   leading=ld, spaceAfter=0, spaceBefore=0),
    }


def table_style(header_bg=HexColor("#eeeeee"), grid_color=HexColor("#d0d0d0")):
    return [
        ("GRID", (0, 0), (-1, -1), 0.5, grid_color),
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("GRID", (3, 0), (3, -1), 0.5, HexColor("#ffffff")),
    ]


LEGEND = ("nom./voc./acc./gén./dat./abl. = "
          "nominatif/vocatif/accusatif/génitif/datif/ablatif, "
          "sg./pl. = singulier/pluriel")


def build_answer_direct(questions, series_num, output, scale=1.0):
    temp = output.replace(".pdf", "_tmp_a.pdf")
    doc = SimpleDocTemplate(temp, pagesize=A4,
                            leftMargin=2 * cm, rightMargin=2 * cm,
                            topMargin=1.5 * cm, bottomMargin=1.5 * cm)
    sty = make_answer_styles(scale)
    story = []
    story.append(Paragraph("<b>Correction — Série n°%d</b>" % series_num, sty["title"]))
    story.append(Paragraph("Déclinaisons — noms. %s" % LEGEND,
                           sty["subtitle"]))

    cw = [0.6 * cm, 4.4 * cm, 2.8 * cm, 0.3 * cm, 0.6 * cm, 4.4 * cm, 2.8 * cm]
    rows = [[Paragraph(h, sty["a_header"]) for h in [
        "N°", "Question", "Forme", "", "N°", "Question", "Forme"]]]
    for idx in range(15):
        ql, nl = questions[idx], idx + 1
        qr, nr = questions[idx + 15], idx + 16
        row = []
        for combo, num in [(ql, nl), (qr, nr)]:
            name, desc = direct_question_text(combo)
            answer = direct_answer(combo)
            row.append(Paragraph("%d" % num, sty["a_num"]))
            row.append(Paragraph("<b>%s</b> — %s" % (name, desc), sty["a"]))
            row.append(Paragraph("<b>%s</b>" % answer, sty["a_bold"]))
            if num == nl:
                row.append(Paragraph("", sty["a"]))  # colonne espaceuse
        rows.append(row)
    story.append(Table(rows, colWidths=cw, repeatRows=1, style=table_style()))
    doc.build(story)
    return temp


def build_answer_reverse(questions, series_num, output, scale=1.0):
    temp = output.replace(".pdf", "_tmp_a.pdf")
    doc = SimpleDocTemplate(temp, pagesize=A4,
                            leftMargin=2 * cm, rightMargin=2 * cm,
                            topMargin=1.5 * cm, bottomMargin=1.5 * cm)
    sty = make_answer_styles(scale)
    story = []
    story.append(Paragraph("<b>Correction — Série n°%d</b>" % series_num, sty["title"]))
    story.append(Paragraph("Reconnaissance de formes (inverse) — noms. %s" % LEGEND,
                           sty["subtitle"]))

    cw = [0.6 * cm, 2.4 * cm, 4.2 * cm, 0.3 * cm, 0.6 * cm, 2.4 * cm, 4.2 * cm]
    rows = [[Paragraph(h, sty["a_header"]) for h in [
        "N°", "Forme", "Analyse", "", "N°", "Forme", "Analyse"]]]
    for idx in range(15):
        fl, nl = questions[idx], idx + 1
        fr, nr = questions[idx + 15], idx + 16
        rows.append([
            Paragraph("%d" % nl, sty["a_num"]),
            Paragraph("<b>%s</b>" % fl, sty["a"]),
            Paragraph(reverse_answer(fl), sty["a"]),
            Paragraph("", sty["a"]),
            Paragraph("%d" % nr, sty["a_num"]),
            Paragraph("<b>%s</b>" % fr, sty["a"]),
            Paragraph(reverse_answer(fr), sty["a"]),
        ])
    story.append(Table(rows, colWidths=cw, repeatRows=1, style=table_style()))
    doc.build(story)
    return temp



# ── Fusion ────────────────────────────────────────────────────────────

def merge_pdfs(p1, p2, out):
    w = PdfWriter()
    w.add_page(PdfReader(p1).pages[0])
    w.add_page(PdfReader(p2).pages[0])
    with open(out, "wb") as f:
        w.write(f)
    os.remove(p1)
    os.remove(p2)



# ── Générateurs ───────────────────────────────────────────────────────

def _answer_page_fits(p2):
    return len(PdfReader(p2).pages) == 1


def gen_direct(series_num):
    global DIRECT_POOL, OUT_DIR
    rng = random.Random(series_num * 42 + 7)
    DIRECT_POOL = build_direct_pool(NAME_SUBSET)
    questions = build_direct_questions(rng, 30)
    output = os.path.join(OUT_DIR, "direct_noms_" + FNAME_PREFIX + "%s_%d.pdf" % (SUBSET_TAG, series_num))

    p1 = output.replace(".pdf", "_tmp_q.pdf")
    c = canvas.Canvas(p1, pagesize=A4)
    draw_direct_page1(c, questions)
    c.save()

    for scale in (1.0, 0.85, 0.7):
        p2 = build_answer_direct(questions, series_num, output, scale)
        if _answer_page_fits(p2):
            break
        os.remove(p2)
    merge_pdfs(p1, p2, output)

    r = PdfReader(output)
    assert len(r.pages) == 2
    assert "Correction" in r.pages[1].extract_text()
    print("  direct_noms_%d.pdf -> 2 pages" % series_num)
    return output


def gen_reverse(series_num):
    global REVERSE_MAP, OUT_DIR
    rng = random.Random(series_num * 99 + 13)
    REVERSE_MAP = build_reverse_pool(NAME_SUBSET)
    questions = build_reverse_questions(rng, 30)
    output = os.path.join(OUT_DIR, "reverse_noms_" + FNAME_PREFIX + "%s_%d.pdf" % (SUBSET_TAG, series_num))

    p1 = output.replace(".pdf", "_tmp_q.pdf")
    c = canvas.Canvas(p1, pagesize=A4)
    draw_reverse_page1(c, questions)
    c.save()

    for scale in (1.0, 0.85, 0.7):
        p2 = build_answer_reverse(questions, series_num, output, scale)
        if _answer_page_fits(p2):
            break
        os.remove(p2)
    merge_pdfs(p1, p2, output)

    r = PdfReader(output)
    assert len(r.pages) == 2
    assert "Correction" in r.pages[1].extract_text()
    print("  reverse_noms_%d.pdf -> 2 pages" % series_num)
    return output


def main():
    parser = argparse.ArgumentParser(description="Génère les fiches de révision — noms")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--direct", nargs="*", type=int, default=None,
                       help="Fiches directes (défaut : séries 1-5)")
    group.add_argument("--reverse", nargs="*", type=int, default=None,
                       help="Fiches inverses (défaut : séries 1-5)")
    group.add_argument("--all", nargs="*", type=int, default=None,
                       help="Les deux types (défaut : séries 1-5)")
    parser.add_argument("--out", default=None, metavar="DIR",
                        help="Répertoire de sortie (défaut : repetitionsnoms).")
    parser.add_argument("--tag", default="", metavar="TAG",
                        help="Préfixe des noms de fichiers (ex. 'lot1').")
    parser.add_argument("--names", nargs="+", default=None, metavar="NOM",
                        help="Restreindre les questions à un sous-ensemble de noms "
                             "(ex. --names templum domus rosa consul civis). "
                             "Fichiers suffixés _<tag> (défaut : _nomset).")
    parser.add_argument("--tag", default="nomset", metavar="TAG",
                        help="Suffixe des noms de fichiers pour un sous-ensemble "
                             "(défaut : nomset).")
    args = parser.parse_args()

    global OUT_DIR, FNAME_PREFIX
    if args.out:
        OUT_DIR = args.out
        os.makedirs(OUT_DIR, exist_ok=True)
    if args.tag:
        FNAME_PREFIX = args.tag if args.tag.endswith("_") else args.tag + "_"
    if args.names is not None:
        global NAME_SUBSET, SUBSET_TAG
        known = set(NOUNS.keys())
        bad = [n for n in args.names if n.lower() not in known]
        if bad:
            parser.error("nom(s) inconnu(s) : %s (disponibles : %s)"
                         % (", ".join(bad), ", ".join(sorted(known))))
        NAME_SUBSET = [n.lower() for n in args.names]
        SUBSET_TAG = "_" + args.tag
        print("Sous-ensemble de noms : " + ", ".join(NAME_SUBSET)
              + "  (tag=%s)" % args.tag)

    def nums(val):
        return range(1, 6) if val is None or len(val) == 0 else val

    if args.direct is not None:
        print("Fiches directes (noms) :")
        for n in nums(args.direct):
            gen_direct(n)
    if args.reverse is not None:
        print("\nFiches inverses (noms) :")
        for n in nums(args.reverse):
            gen_reverse(n)
    if args.all is not None:
        print("Fiches (noms, directes + inverses) :")
        for n in nums(args.all):
            gen_direct(n)
            gen_reverse(n)

    print("\nPDFs du répertoire :")
    for f in sorted(glob.glob(os.path.join(OUTPUT_DIR, "direct_noms_*.pdf"))) + \
            sorted(glob.glob(os.path.join(OUTPUT_DIR, "reverse_noms_*.pdf"))):
        print("  %s" % os.path.basename(f))
    print("Terminé.")


if __name__ == "__main__":
    main()
