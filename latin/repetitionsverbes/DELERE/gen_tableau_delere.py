#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Génère conjugaison_delere_complet.pdf — tableau complet de conjugaison
latine pour DELERE (page 1 : formes actives, page 2 : formes passives).

Formes vérifiées le 16 nov. 2026 sur le Wiktionnaire latin (en.wiktionary.org)
et la table de conjugaison du Wiktionnaire francophone (fr.wiktionary.org).
Usage : python3 gen_tableau_delere.py [repertoire_sortie]  (défaut : repertoire du script)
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
OUTPUT = os.path.join(BASE_DIR, "conjugaison_delere_complet.pdf")

PERS = ["je", "tu", "il/elle", "nous", "vous", "ils/elles"]

# data[voice][mood] = [(nom_du_temps, [6 formes]), ...]  (forme indexee par personne)
DATA = {'voix active': {'INDICATIF': [("Présent<br/><i><font size='8'>je détruis</font></i>", ['deleo', 'deles', 'delet', 'delemus', 'deletis', 'delent']), ("Imparfait<br/><i><font size='8'>je détruisais</font></i>", ['delebam', 'delebas', 'delebat', 'delebamus', 'delebatis', 'delebant']), ("Parfait<br/><i><font size='8'>j'ai détruit</font></i>", ['delevi', 'delevisti', 'delevit', 'delevimus', 'delevistis', 'deleverunt / delevere']), ("Plus-que-parfait<br/><i><font size='8'>j'avais détruit</font></i>", ['deleveram', 'deleveras', 'deleverat', 'deleveramus', 'deleveratis', 'deleverant']), ("Futur simple<br/><i><font size='8'>je détruirai</font></i>", ['delebo', 'delebis', 'delebit', 'delebimus', 'delebitis', 'delebunt']), ("Futur antérieur<br/><i><font size='8'>j'aurai détruit</font></i>", ['delevero', 'deleveris', 'deleverit', 'deleverimus', 'deleveritis', 'deleverint'])], 'SUBJONCTIF': [("Présent<br/><i><font size='8'>que je détruise</font></i>", ['deleam', 'deleas', 'deleat', 'deleamus', 'deleatis', 'deleant']), ("Imparfait<br/><i><font size='8'>que je détruisse</font></i>", ['delerem', 'deleres', 'deleret', 'deleremus', 'deleretis', 'delerent']), ("Parfait<br/><i><font size='8'>que j'aie détruit</font></i>", ['deleverim', 'deleveris', 'deleverit', 'deleverimus', 'deleveritis', 'deleverint']), ("Plus-que-parfait<br/><i><font size='8'>que j'eusse détruit</font></i>", ['delevissem', 'delevisses', 'delevisset', 'delevissemus', 'delevissetis', 'delevissent'])]}, 'voix passive': {'INDICATIF': [("Présent<br/><i><font size='8'>je suis détruit(e)</font></i>", ['deleor', 'delere / deleris', 'deletur', 'delemur', 'delimini', 'delentur']), ("Imparfait<br/><i><font size='8'>j'étais détruit(e)</font></i>", ['delebar', 'delebare / delebaris', 'delebatur', 'delebamur', 'delebamini', 'delebantur']), ("Parfait<br/><i><font size='8'>j'ai été détruit(e)</font></i>", ['deletus sum', 'deletus es', 'deletus est', 'deleti sumus', 'deleti estis', 'deleti sunt']), ("Plus-que-parfait<br/><i><font size='8'>j'avais été détruit(e)</font></i>", ['deletus eram', 'deletus eras', 'deletus erat', 'deleti eramus', 'deleti eratis', 'deleti erant']), ("Futur simple<br/><i><font size='8'>je serai détruit(e)</font></i>", ['delebor', 'delebere / deleberis', 'delebitur', 'delebimur', 'delebimini', 'delebuntur']), ("Futur antérieur<br/><i><font size='8'>j'aurai été détruit(e)</font></i>", ['deletus ero', 'deletus eris', 'deletus erit', 'deleti erimus', 'deleti eritis', 'deleti erunt'])], 'SUBJONCTIF': [("Présent<br/><i><font size='8'>que je sois détruit(e)</font></i>", ['delear', 'deleare / delearis', 'deleatur', 'deleamur', 'deleamini', 'deleantur']), ("Imparfait<br/><i><font size='8'>que je fusse détruit(e)</font></i>", ['delerer', 'delerere / delereris', 'deleretur', 'deleremur', 'deleremini', 'delerentur']), ("Parfait<br/><i><font size='8'>que j'aie été détruit(e)</font></i>", ['deletus sim', 'deletus sis', 'deletus sit', 'deleti simus', 'deleti sitis', 'deleti sint']), ("Plus-que-parfait<br/><i><font size='8'>que j'eusse été détruit(e)</font></i>", ['deletus essem', 'deletus esses', 'deletus esset', 'deleti essemus', 'deleti essetis', 'deleti essent'])]}}

# Rubriques non personnelles par voix :
# (titre, [(label_ligne, forme, traduction_francaise_ou_None), ...])
EXTRA = {'voix active': [('IMPÉRATIF PRÉSENT', [('2e sg (tu)', 'dele', None), ('2e pl (vous)', 'delete', None)]), ('INFINITIF', [('Présent', 'delere', 'détruire'), ('Parfait (passé)', 'delevisse', 'avoir détruit'), ('Futur', 'deleturus, -a, -um esse', 'être sur le point de détruire')]), ('PARTICIPE', [('Présent', 'delens, delentis', 'détruisant'), ('Futur', 'deleturus, -a, -um', 'sur le point de détruire, devant détruire'), ('Parfait', "— (n'existe pas)", None)]), ('SUPIN', [('Accusatif (but)', 'deletum', 'pour détruire')])], 'voix passive': [('IMPÉRATIF PRÉSENT', [('2e sg (tu)', 'delere', None), ('2e pl (vous)', 'delimini', None)]), ('INFINITIF', [('Présent', 'deleri', 'être détruit(e)'), ('Parfait (passé)', 'deletum esse', 'avoir été détruit(e)'), ('Futur', 'deletum iri', 'devoir être détruit(e)')]), ('PARTICIPE', [('Présent', "— (n'existe pas)", None), ('Futur (gérondif)', 'delendus, -a, -um', 'devant être détruit(e)'), ('Parfait', 'deletus, -a, -um', 'détruit(e), ayant été détruit(e)')]), ('SUPIN', [('Ablatif', 'deletu', 'à être détruit(e)')])]}

# Notes de bas de page (page passif)
NOTES = ["Parfait, plus-que-parfait, futur antérieur (passif) : participe deletus, -a, -um + sum/eram/ero/sim/essem. L'accord se fait avec le sujet (deleta sum, deletae estis, etc.).", '2e sg. des temps simples du passif : les deux variantes existent (delere = deleris ; delebare = delebaris ; delebere = deleberis ; deleare = delearis ; delerere = delereris).', "3e pl. de l'indicatif parfait actif : deleverunt, avec la variante « longue » « delevere » (fréquente en poésie).", 'Attention au thème du supin : « deletus, deletum, deletu, deleturus » (tous sur « delet- ») — le thème « delit- » (delitus, delitum) appartient à « delino », pas à « deleo ». Le participe présent « delens, delentis » est rare mais attesté. Le parfait « delevi » est régulier.', 'Formes vérifiées le 16 nov. 2026 sur le Wiktionnaire latin, entrée « deleo » (en.wiktionary.org) et la table de conjugaison du Wiktionnaire francophone (fr.wiktionary.org, Conjugaison:latin/deleo).']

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
    story.append(Paragraph("<b>Conjugaison latine complète — deleo, delere, delevi, deletum</b>", sty["title"]))
    story.append(Paragraph("« détruire, effacer » — 2e conjugaison — Indicatif &amp; Subjonctif, actif &amp; passif", sty["verb"]))

    for vi, (voice, moods) in enumerate(DATA.items()):
        if vi > 0:
            story.append(PageBreak())
        for mood, tenses in moods.items():
            story.append(Paragraph(f"{mood} — {voice}", sty["sec"]))
            story.append(_conjugation_table(sty, tenses))
        for title, rows in EXTRA[voice]:
            story.append(Paragraph(f"{title} — {voice}", sty["sec"]))
            story.append(_mini_table(sty, rows))
        if voice == "voix passive":
            for note in NOTES:
                story.append(Paragraph(note, sty["note"]))

    doc.build(story)
    print(f"Created: {OUTPUT}")

if __name__ == "__main__":
    build()
