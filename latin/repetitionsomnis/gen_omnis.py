#!/usr/bin/env python3
"""
Generate omnis, omne exercise PDFs (direct and reverse).

Each PDF: 2 pages A4
  Page 1: 30 questions in 2 columns (15 per column), spread over full A4 height
  Page 2: answer key (single 2-block table, all 30 entries)

Output: same directory as this script.
Produces: direct_omnis_1..5.pdf and reverse_omnis_1..5.pdf

Usage:
    python3 gen_omnis.py                      # default: series 1-5, both types
    python3 gen_omnis.py --direct              # direct only, series 1-5
    python3 gen_omnis.py --reverse             # reverse only, series 1-5
    python3 gen_omnis.py --direct 7 8 9        # direct series 7,8,9
    python3 gen_omnis.py --all 1 10            # both types, series 1-10
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm, mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.colors import HexColor
from reportlab.pdfgen import canvas
import random
import os
import glob
import argparse

OUTPUT_DIR = "/home/hermes/nasdcsr/CTR/CI/DCSR/abarenco/default/D2c/hermes/lapo/latin/repetitionsomnis"

# ── Declension data ────────────────────────────────────────────────────

DIRECT_FORMS = {
    "omnis": [
        ("masculin", "nominatif", "singulier"),
        ("feminin", "nominatif", "singulier"),
        ("masculin", "genitif", "singulier"),
        ("feminin", "genitif", "singulier"),
        ("neutre", "genitif", "singulier"),
    ],
    "omne": [
        ("neutre", "nominatif", "singulier"),
        ("neutre", "accusatif", "singulier"),
    ],
    "omnem": [
        ("masculin", "accusatif", "singulier"),
        ("feminin", "accusatif", "singulier"),
    ],
    "omni": [
        ("masculin", "datif", "singulier"),
        ("feminin", "datif", "singulier"),
        ("neutre", "datif", "singulier"),
        ("masculin", "ablatif", "singulier"),
        ("feminin", "ablatif", "singulier"),
        ("neutre", "ablatif", "singulier"),
    ],
    "omnes": [
        ("masculin", "nominatif", "pluriel"),
        ("feminin", "nominatif", "pluriel"),
        ("masculin", "accusatif", "pluriel"),
        ("feminin", "accusatif", "pluriel"),
    ],
    "omnia": [
        ("neutre", "nominatif", "pluriel"),
        ("neutre", "accusatif", "pluriel"),
    ],
    "omnium": [
        ("masculin", "genitif", "pluriel"),
        ("feminin", "genitif", "pluriel"),
        ("neutre", "genitif", "pluriel"),
    ],
    "omnibus": [
        ("masculin", "datif", "pluriel"),
        ("feminin", "datif", "pluriel"),
        ("neutre", "datif", "pluriel"),
        ("masculin", "ablatif", "pluriel"),
        ("feminin", "ablatif", "pluriel"),
        ("neutre", "ablatif", "pluriel"),
    ],
}

# Reverse: (genre, cas, nombre) -> form
REVERSE_MAP = {}
for g in ["masculin", "feminin", "neutre"]:
    REVERSE_MAP[(g, "nominatif", "singulier")] = "omnis" if g != "neutre" else "omne"
    REVERSE_MAP[(g, "accusatif", "singulier")] = "omnem" if g != "neutre" else "omne"
    REVERSE_MAP[(g, "genitif", "singulier")] = "omnis"
    REVERSE_MAP[(g, "datif", "singulier")] = "omni"
    REVERSE_MAP[(g, "ablatif", "singulier")] = "omni"
    REVERSE_MAP[(g, "nominatif", "pluriel")] = "omnes" if g != "neutre" else "omnia"
    REVERSE_MAP[(g, "accusatif", "pluriel")] = "omnes" if g != "neutre" else "omnia"
    REVERSE_MAP[(g, "genitif", "pluriel")] = "omnium"
    REVERSE_MAP[(g, "datif", "pluriel")] = "omnibus"
    REVERSE_MAP[(g, "ablatif", "pluriel")] = "omnibus"

REVERSE_COMBOS = list(REVERSE_MAP.keys())


# ── Display helpers ────────────────────────────────────────────────────

def genre_full(g):
    return {"masculin": "masculin", "feminin": "f\u00e9minin", "neutre": "neutre"}[g]


def cas_full(c):
    return {"nominatif": "nominatif", "accusatif": "accusatif",
            "genitif": "g\u00e9nitif", "datif": "datif", "ablatif": "ablatif"}[c]


def nombre_full(n):
    return {"singulier": "singulier", "pluriel": "pluriel"}[n]


def genre_short(g):
    return {"masculin": "masc.", "feminin": "f\u00e9m.", "neutre": "neut."}[g]


def cas_short(c):
    return {"nominatif": "nom.", "accusatif": "acc.",
            "genitif": "g\u00e9n.", "datif": "dat.", "ablatif": "abl."}[c]


def nombre_short(n):
    return {"singulier": "sg.", "pluriel": "pl."}[n]


# ── Question builders ──────────────────────────────────────────────────

def build_direct_questions(rng, count=30):
    pool = []
    for form, analyses in DIRECT_FORMS.items():
        pool.extend([form] * len(analyses))
    return [rng.choice(pool) for _ in range(count)]


def build_reverse_questions(rng, count=30):
    combos = list(REVERSE_COMBOS[:])
    rng.shuffle(combos)
    return combos[:count]


# ── Page 1: Canvas (questions) ─────────────────────────────────────────
# PDF coordinates: origin bottom-left, y grows upward.
# Content region: y from bm (bottom) to ph - tm (top).

def page1_header(c, pw, ph, tm, title, subtitle, instruction):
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
    lm = 2*cm
    tm = 1.8*cm
    bm = 1.8*cm
    gap = 1*cm
    col_w = (pw - 2*lm - gap) / 2.0
    x_left = lm
    x_right = lm + col_w + gap

    page1_header(c, pw, ph, tm,
                 "Exercice de reconnaissance de formes",
                 "omnis, omnis, omne \u2014 D\u00e9clinaison de l'adjectif \u00ab tout \u00bb",
                 "Indiquez toutes les combinaisons possibles (genre, cas, nombre).")

    q_top = ph - tm - 34      # below the instruction line
    q_bot = bm               # bottom of the content region
    q_h = (q_top - q_bot) / 15.0

    for i in range(15):
        y = q_top - q_h * (i + 0.5)   # slot i center (i=0 at top)
        draw_one_direct(c, x_left, y, i + 1, questions[i])
        draw_one_direct(c, x_right, y, i + 16, questions[i + 15])


def draw_one_direct(c, x, y, num, form):
    c.setFont("Times-Italic", 13)
    c.drawString(x, y + 13, "%d. %s" % (num, form))
    c.setLineWidth(0.5)
    c.setStrokeColor(HexColor("#bbbbbb"))
    line_w = 215
    for dy in (-2, -14, -26):
        c.line(x + 8, y + dy, x + 8 + line_w, y + dy)
    c.setFillColor(HexColor("#000000"))


def draw_reverse_page1(c, questions):
    pw, ph = A4
    lm = 2*cm
    tm = 1.8*cm
    bm = 1.8*cm
    gap = 1*cm
    col_w = (pw - 2*lm - gap) / 2.0
    x_left = lm
    x_right = lm + col_w + gap

    page1_header(c, pw, ph, tm,
                 "Exercice de formes \u2014 inverse",
                 "omnis, omnis, omne \u2014 Quelle est la forme ?",
                 "\u00c9crivez la forme correcte de omnis.")

    q_top = ph - tm - 34
    q_bot = bm
    q_h = (q_top - q_bot) / 15.0

    for i in range(15):
        y = q_top - q_h * (i + 0.5)
        draw_one_reverse(c, x_left, y, i + 1, questions[i])
        draw_one_reverse(c, x_right, y, i + 16, questions[i + 15])


def draw_one_reverse(c, x, y, num, combo):
    g, c2, n = combo
    desc = "%s, %s, %s" % (genre_full(g), cas_full(c2), nombre_full(n))
    c.setFont("Times-Italic", 13)
    c.drawString(x, y + 13, "%d. %s" % (num, desc))
    c.setFont("Helvetica", 9)
    c.setFillColor(HexColor("#999999"))
    c.drawString(x + 8, y - 8, "Forme : .....................................................")
    c.setFillColor(HexColor("#000000"))


# ── Page 2: answer key (single table, all 30 entries) ─────────────────

def make_answer_styles(scale=1.0):
    fs = 8 * scale
    ld = 10 * scale
    return {
        "title": ParagraphStyle("T", fontName="Helvetica-Bold", fontSize=14,
                                spaceAfter=0, alignment=TA_CENTER),
        "subtitle": ParagraphStyle("ST", fontName="Helvetica", fontSize=9.5,
                                   spaceAfter=2*mm, alignment=TA_CENTER,
                                   textColor=HexColor("#555555")),
        "a": ParagraphStyle("A", fontName="Times", fontSize=fs,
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


def build_answer_direct(questions, series_num, output, scale=1.0):
    temp = output.replace(".pdf", "_tmp_a.pdf")
    doc = SimpleDocTemplate(temp, pagesize=A4,
                            leftMargin=2*cm, rightMargin=2*cm,
                            topMargin=1.5*cm, bottomMargin=1.5*cm)
    sty = make_answer_styles(scale)
    story = []
    story.append(Paragraph(
        "<b>Correction \u2014 Serie n\u00b0%d</b>" % series_num, sty["title"]))
    story.append(Paragraph(
        "<i>omnis, omnis, omne</i> \u2014 Reconnaissance de formes "
        "(masc. = masculin, f\u00e9m. = f\u00e9minin, neut. = neutre, "
        "nom./acc./g\u00e9n./dat./abl. = nominatif/accusatif/g\u00e9nitif/datif/ablatif, "
        "sg./pl. = singulier/pluriel)", sty["subtitle"]))

    cw = [0.6*cm, 1.9*cm, 5.2*cm, 0.3*cm, 0.6*cm, 1.9*cm, 5.2*cm]
    rows = [[Paragraph(h, sty["a_header"]) for h in [
        "N\u00b0", "Forme", "Analyses", "", "N\u00b0", "Forme", "Analyses"]]]
    for idx in range(15):
        fl, nl = questions[idx], idx + 1
        fr, nr = questions[idx + 15], idx + 16
        row = []
        for form, num in [(fl, nl), (fr, nr)]:
            parts = ["%s %s %s" % (genre_short(g), cas_short(c2), nombre_short(n))
                     for g, c2, n in DIRECT_FORMS[form]]
            row.append(Paragraph("%d" % num, sty["a_num"]))
            row.append(Paragraph("<i>%s</i>" % form, sty["a_bold"]))
            row.append(Paragraph("<br/>".join(parts), sty["a"]))
            if num == nl:
                row.append(Paragraph("", sty["a"]))  # spacer col
        rows.append(row)
    story.append(Table(rows, colWidths=cw, repeatRows=1,
                       style=table_style()))
    doc.build(story)
    return temp


def build_answer_reverse(questions, series_num, output, scale=1.0):
    temp = output.replace(".pdf", "_tmp_a.pdf")
    doc = SimpleDocTemplate(temp, pagesize=A4,
                            leftMargin=2*cm, rightMargin=2*cm,
                            topMargin=1.5*cm, bottomMargin=1.5*cm)
    sty = make_answer_styles(scale)
    story = []
    story.append(Paragraph(
        "<b>Correction \u2014 Serie n\u00b0%d</b>" % series_num, sty["title"]))
    story.append(Paragraph(
        "<i>omnis, omnis, omne</i> \u2014 Exercice inverse", sty["subtitle"]))

    cw = [0.6*cm, 4.3*cm, 2.4*cm, 0.3*cm, 0.6*cm, 4.3*cm, 2.4*cm]
    rows = [[Paragraph(h, sty["a_header"]) for h in [
        "N\u00b0", "Genre / Cas / Nombre", "Forme",
        "", "N\u00b0", "Genre / Cas / Nombre", "Forme"]]]
    for idx in range(15):
        cl, nl = questions[idx], idx + 1
        cr, nr = questions[idx + 15], idx + 16
        g, c2, n = cl
        desc_l = "%s, %s, %s" % (genre_full(g), cas_full(c2), nombre_full(n))
        fl2 = REVERSE_MAP[cl]
        g2, c3, n2 = cr
        desc_r = "%s, %s, %s" % (genre_full(g2), cas_full(c3), nombre_full(n2))
        fr2 = REVERSE_MAP[cr]
        rows.append([
            Paragraph("%d" % nl, sty["a_num"]),
            Paragraph(desc_l, sty["a"]),
            Paragraph("<i>%s</i>" % fl2, sty["a_bold"]),
            Paragraph("", sty["a"]),
            Paragraph("%d" % nr, sty["a_num"]),
            Paragraph(desc_r, sty["a"]),
            Paragraph("<i>%s</i>" % fr2, sty["a_bold"]),
        ])
    story.append(Table(rows, colWidths=cw, repeatRows=1,
                       style=table_style()))
    doc.build(story)
    return temp


# ── PDF merge ──────────────────────────────────────────────────────────

def merge_pdfs(p1, p2, out):
    from pypdf import PdfReader, PdfWriter
    w = PdfWriter()
    w.add_page(PdfReader(p1).pages[0])
    w.add_page(PdfReader(p2).pages[0])
    with open(out, "wb") as f:
        w.write(f)
    os.remove(p1)
    os.remove(p2)


# ── Generators ─────────────────────────────────────────────────────────

def gen_direct(series_num):
    rng = random.Random(series_num * 42 + 7)
    questions = build_direct_questions(rng, 30)
    output = os.path.join(OUTPUT_DIR, "direct_omnis_%d.pdf" % series_num)

    p1 = output.replace(".pdf", "_tmp_q.pdf")
    c = canvas.Canvas(p1, pagesize=A4)
    draw_direct_page1(c, questions)
    c.save()

    # Answer key must be exactly 1 page; shrink font if needed
    from pypdf import PdfReader
    for scale in (1.0, 0.85, 0.7):
        p2 = build_answer_direct(questions, series_num, output, scale)
        if len(PdfReader(p2).pages) == 1:
            break
        os.remove(p2)
    merge_pdfs(p1, p2, output)

    r = PdfReader(output)
    pg = len(r.pages)
    print("  direct_omnis_%d.pdf -> %d pages" % (series_num, pg))
    assert pg == 2, "Expected 2 pages, got %d" % pg
    assert "Correction" in r.pages[1].extract_text()
    return output


def gen_reverse(series_num):
    rng = random.Random(series_num * 99 + 13)
    questions = build_reverse_questions(rng, 30)
    output = os.path.join(OUTPUT_DIR, "reverse_omnis_%d.pdf" % series_num)

    p1 = output.replace(".pdf", "_tmp_q.pdf")
    c = canvas.Canvas(p1, pagesize=A4)
    draw_reverse_page1(c, questions)
    c.save()

    from pypdf import PdfReader
    for scale in (1.0, 0.85, 0.7):
        p2 = build_answer_reverse(questions, series_num, output, scale)
        if len(PdfReader(p2).pages) == 1:
            break
        os.remove(p2)
    merge_pdfs(p1, p2, output)

    r = PdfReader(output)
    pg = len(r.pages)
    print("  reverse_omnis_%d.pdf -> %d pages" % (series_num, pg))
    assert pg == 2, "Expected 2 pages, got %d" % pg
    assert "Correction" in r.pages[1].extract_text()
    return output


def main():
    parser = argparse.ArgumentParser(description="Generate omnis exercise PDFs")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--direct", nargs="*", type=int, default=None,
                       help="Direct exercises (default: series 1-5)")
    group.add_argument("--reverse", nargs="*", type=int, default=None,
                       help="Reverse exercises (default: series 1-5)")
    group.add_argument("--all", nargs="*", type=int, default=None,
                       help="Both types (default: series 1-5)")
    args = parser.parse_args()

    def nums(val):
        return range(1, 6) if val is None or len(val) == 0 else val

    if args.direct is not None:
        print("Direct exercises:")
        for n in nums(args.direct):
            gen_direct(n)
    if args.reverse is not None:
        print("\nReverse exercises:")
        for n in nums(args.reverse):
            gen_reverse(n)
    if args.all is not None:
        print("All exercises:")
        for n in nums(args.all):
            gen_direct(n)
            gen_reverse(n)

    print("\nAll PDFs:")
    for f in sorted(glob.glob(os.path.join(OUTPUT_DIR, "*.pdf"))):
        print("  %s" % os.path.basename(f))
    print("Done!")


if __name__ == "__main__":
    main()
