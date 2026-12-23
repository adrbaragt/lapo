#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Génère conjugaison_blandiri_complet.pdf — tableau complet de conjugaison latine pour BLANDIRI
(blandior), verbe déponent de la 3e conjugaison mixte (-io).
Page 1 : système présent (formes passives de sens actif) — indicatif
Présent/Imparfait/Futur simple, subjonctif Présent/Imparfait, impératif et
infinitif. Page 2 : système parfait (participe + sum) — indicatif
Parfait/Plus-que-parfait/Futur antérieur, subjonctif Parfait/Plus-que-parfait,
participes, gérondif et supin.

Formes vérifiées le 23 déc. 2026 sur le Wiktionnaire latin (entrée « blandior »,
en.wiktionary.org) et la table de conjugaison du Wiktionnaire francophone
(fr.wiktionary.org, Conjugaison:latin/blandior).
Usage : python3 gen_tableau_blandiri.py [repertoire_sortie]  (defaut : repertoire du script)
"""

import os
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm, mm
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                PageBreak, TableStyle)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.colors import HexColor

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if len(sys.argv) > 1:
    BASE_DIR = sys.argv[1]
OUTPUT_NAME = 'conjugaison_blandiri_complet.pdf'
OUTPUT = os.path.join(BASE_DIR, OUTPUT_NAME)

PERS = ["je", "tu", "il/elle", "nous", "vous", "ils/elles"]

# data[système][mood] = [(nom_du_temps, [6 formes]), ...]  (forme indexee par personne)
TITRE = 'Conjugaison latine complète — blandior, blandiris, blandiri, blanditus sum'
SOUS_TITRE = '« flatter, caresser » — verbe déponent de la 3e conjugaison mixte (-io) — Indicatif &amp; Subjonctif, systèmes présent et parfait'

DATA = {'système présent (formes passives, sens actif)': {'INDICATIF': [["Présent<br/><i><font size='8'>je flatte</font></i>", ['blandior', 'blandire / blandiris', 'blanditur', 'blandimur', 'blandimini', 'blandiuntur']], ["Imparfait<br/><i><font size='8'>je flattais</font></i>", ['blandiebar', 'blandiebare / blandiebaris', 'blandiebatur', 'blandiebamur', 'blandiebamini', 'blandiebantur']], ["Futur simple<br/><i><font size='8'>je flatterai</font></i>", ['blandiar', 'blandiere / blandieris', 'blandietur', 'blandiemur', 'blandiemini', 'blandientur']]], 'SUBJONCTIF': [["Présent<br/><i><font size='8'>que je flatte</font></i>", ['blandiar', 'blandiare / blandiaris', 'blandiatur', 'blandiamur', 'blandiamini', 'blandiantur']], ["Imparfait<br/><i><font size='8'>que je flattasse</font></i>", ['blandirer', 'blandirere / blandireris', 'blandiretur', 'blandiremur', 'blandiremini', 'blandirentur']]]}, 'système parfait (participe + sum)': {'INDICATIF': [["Parfait<br/><i><font size='8'>j'ai flatté</font></i>", ['blanditus sum', 'blanditus es', 'blanditus est', 'blanditi sumus', 'blanditi estis', 'blanditi sunt']], ["Plus-que-parfait<br/><i><font size='8'>j'avais flatté</font></i>", ['blanditus eram', 'blanditus eras', 'blanditus erat', 'blanditi eramus', 'blanditi eratis', 'blanditi erant']], ["Futur antérieur<br/><i><font size='8'>j'aurai flatté</font></i>", ['blanditus ero', 'blanditus eris', 'blanditus erit', 'blanditi erimus', 'blanditi eritis', 'blanditi erint']]], 'SUBJONCTIF': [["Parfait<br/><i><font size='8'>que j'aie flatté</font></i>", ['blanditus sim', 'blanditus sis', 'blanditus sit', 'blanditi simus', 'blanditi sitis', 'blanditi sint']], ["Plus-que-parfait<br/><i><font size='8'>que j'eusse flatté</font></i>", ['blanditus essem', 'blanditus esses', 'blanditus esset', 'blanditi essemus', 'blanditi essetis', 'blanditi essent']]]}}

# Rubriques non personnelles par système :
# (titre, [(label_ligne, forme, traduction_francaise_ou_None), ...])
EXTRA = {'système présent (formes passives, sens actif)': [('IMPÉRATIF PRÉSENT', [('2e sg (tu)', 'blandire', None), ('2e pl (vous)', 'blandimini', None)]), ('INFINITIF', [('Présent', 'blandiri', 'flatter, caresser'), ('Parfait (passé)', 'blanditus, -a, -um esse', 'avoir flatté'), ('Futur', 'blanditurus, -a, -um esse', 'être sur le point de flatter')])], 'système parfait (participe + sum)': [('PARTICIPE', [('Présent', 'blandiens, blandientis', 'qui flatte'), ('Futur', 'blanditurus, -a, -um', 'sur le point de flatter, devant flatter'), ('Parfait', 'blanditus, -a, -um', 'ayant flatté')]), ('GÉRONDIF & SUPIN', [('Gérondif', 'blandiendum', 'flatter (nom verbal)'), ('Gérondif', 'blandiendus, -a, -um', 'devant être flatté'), ('Supin (acc.)', 'blanditum', 'pour flatter'), ('Supin (abl.)', 'blanditu', 'à flatter')])]}

# Notes de bas de page (page 2)
NOTES = ["Verbe déponent : il n'existe qu'avec des formes passives de sens actif (blandior = « je flatte »). Système parfait construit sur le participe blanditus, -a, -um + sum/eram/ero/sim/essem ; l'accord se fait avec le sujet (blanditusa sum, blanditusae estis, etc.).", 'Verbe de la 3e conjugaison en -io (« mixte »), comme capio : blandiuntur, blandientur, blandiendum.', '2e sg. des temps simples : les deux variantes existent (blandire = blandiris ; blandiebare = blandiebaris ; blandiere = blandieris ; blandiare = blandiaris ; blandirere = blandireris).', 'Le gérondif « blandiendus, -a, -um » présente une variante rare « blandiundus ». Infinitif parfait : on rencontre aussi la forme invariable « blanditum esse » ; au futur, la tournure « blanditum fore » se rencontre à côté de « blanditurus, -a, -um esse ».', 'Formes vérifiées le 23 déc. 2026 sur le Wiktionnaire latin, entrée « blandior » (en.wiktionary.org) et la table de conjugaison du Wiktionnaire francophone (fr.wiktionary.org, Conjugaison:latin/blandior).']

PAGE_W = 18.4  # cm utilisables (A4 21 cm - 2 x 1.3 cm de marges)
LABEL_W = 2.4  # cm pour la colonne des personnes


def _styles():
    return {
        "title": ParagraphStyle("T", fontName="Helvetica-Bold", fontSize=15,
                                spaceAfter=1*mm, alignment=TA_CENTER),
        "verb": ParagraphStyle("V", fontName="Times-Italic", fontSize=11,
                               spaceAfter=4*mm, alignment=TA_CENTER,
                               textColor=HexColor("#444444")),
        "sec": ParagraphStyle("S", fontName="Helvetica-Bold", fontSize=10.5,
                              spaceBefore=4*mm, spaceAfter=1.5*mm),
        "th": ParagraphStyle("TH", fontName="Helvetica-Bold", fontSize=7.5,
                             leading=9, alignment=TA_CENTER,
                             textColor=HexColor("#ffffff")),
        "tl": ParagraphStyle("TL", fontName="Helvetica-Bold", fontSize=8.5,
                             leading=10, textColor=HexColor("#333333")),
        "td": ParagraphStyle("TD", fontName="Times", fontSize=9.5, leading=11,
                             alignment=TA_CENTER),
        "note": ParagraphStyle("N", fontName="Helvetica", fontSize=7,
                               leading=9, textColor=HexColor("#666666"),
                               spaceBefore=1.2*mm),
    }


def _conjugation_table(sty, tenses):
    """Lignes = personnes, colonnes = temps."""
    n = len(tenses)
    col_w = [LABEL_W*cm] + [((PAGE_W - LABEL_W) / n)*cm]*n
    header = [Paragraph("Personne", sty["th"])] + \
             [Paragraph(name, sty["th"]) for name, _ in tenses]
    data = [header]
    for pi, person in enumerate(PERS):
        data.append([Paragraph(person, sty["tl"])] +
                    [Paragraph(forms[pi], sty["td"]) for _, forms in tenses])
    t = Table(data, colWidths=col_w, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), HexColor("#3b5a7a")),
        ("BACKGROUND", (0, 1), (0, -1), HexColor("#eef2f6")),
        ("GRID", (0, 0), (-1, -1), 0.4, HexColor("#b8c4d0")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
    ]))
    return t


def _mini_table(sty, rows):
    """Tableau non personnel : une ligne par (label, forme)"""
    data = [[Paragraph(lbl, sty["th"]) for lbl, _, _ in rows]]
    cells = []
    for _, form, trad in rows:
        if trad:
            cells.append(Paragraph(f"{form}<br/><i><font color='#444444'>{trad}</font></i>", sty["td"]))
        else:
            cells.append(Paragraph(form, sty["td"]))
    data.append(cells)
    n = len(rows)
    col_w = [(PAGE_W / n)*cm]*n
    t = Table(data, colWidths=col_w, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), HexColor("#3b5a7a")),
        ("GRID", (0, 0), (-1, -1), 0.4, HexColor("#b8c4d0")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
    ]))
    return t


def build():
    sty = _styles()
    doc = SimpleDocTemplate(OUTPUT, pagesize=A4,
                            leftMargin=1.3*cm, rightMargin=1.3*cm,
                            topMargin=1.4*cm, bottomMargin=1.2*cm)
    story = []
    story.append(Paragraph("<b>" + TITRE + "</b>", sty["title"]))
    story.append(Paragraph(SOUS_TITRE, sty["verb"]))

    for vi, (sysname, moods) in enumerate(DATA.items()):
        if vi > 0:
            story.append(PageBreak())
        for mood, tenses in moods.items():
            story.append(Paragraph(f"{mood} — {sysname}", sty["sec"]))
            story.append(_conjugation_table(sty, tenses))
        for title, rows in EXTRA[sysname]:
            story.append(Paragraph(f"{title} — {sysname}", sty["sec"]))
            story.append(_mini_table(sty, rows))
        if vi == 1:
            for note in NOTES:
                story.append(Paragraph(note, sty["note"]))

    doc.build(story)
    print(f"Created: {OUTPUT}")


if __name__ == "__main__":
    build()
