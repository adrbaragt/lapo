#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Génère conjugaison_legere_complet.pdf — tableau complet de conjugaison
latine pour LEGERE (page 1 : formes actives, page 2 : formes passives).

Formes vérifiées le 16 nov. 2026 sur le Wiktionnaire latin (en.wiktionary.org)
et la table de conjugaison du Wiktionnaire francophone (fr.wiktionary.org).
Usage : python3 gen_tableau_legere.py [repertoire_sortie]  (défaut : repertoire du script)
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
OUTPUT = os.path.join(BASE_DIR, "conjugaison_legere_complet.pdf")

PERS = ["je", "tu", "il/elle", "nous", "vous", "ils/elles"]

# data[voice][mood] = [(nom_du_temps, [6 formes]), ...]  (forme indexee par personne)
DATA = {'voix active': {'INDICATIF': [("Présent<br/><i><font size='8'>je lis</font></i>", ['lego', 'legis', 'legit', 'legimus', 'legitis', 'legunt']), ("Imparfait<br/><i><font size='8'>je lisais</font></i>", ['legebam', 'legebas', 'legebat', 'legebamus', 'legebatis', 'legebant']), ("Parfait<br/><i><font size='8'>j'ai lu</font></i>", ['legi', 'legisti', 'legit', 'legimus', 'legistis', 'legerunt / legere']), ("Plus-que-parfait<br/><i><font size='8'>j'avais lu</font></i>", ['legeram', 'legeras', 'legerat', 'legeramus', 'legeratis', 'legerant']), ("Futur simple<br/><i><font size='8'>je lirai</font></i>", ['legam', 'leges', 'leget', 'legemus', 'legetis', 'legent']), ("Futur antérieur<br/><i><font size='8'>j'aurai lu</font></i>", ['legero', 'legeris', 'legerit', 'legerimus', 'legeritis', 'legerint'])], 'SUBJONCTIF': [("Présent<br/><i><font size='8'>que je lise</font></i>", ['legam', 'legas', 'legat', 'legamus', 'legatis', 'legant']), ("Imparfait<br/><i><font size='8'>que je lusse</font></i>", ['legerem', 'legeres', 'legeret', 'legeremus', 'legeretis', 'legerent']), ("Parfait<br/><i><font size='8'>que j'aie lu</font></i>", ['legerim', 'legeris', 'legerit', 'legerimus', 'legeritis', 'legerint']), ("Plus-que-parfait<br/><i><font size='8'>que j'eusse lu</font></i>", ['legissem', 'legisses', 'legisset', 'legissemus', 'legissetis', 'legissent'])]}, 'voix passive': {'INDICATIF': [("Présent<br/><i><font size='8'>je suis lu(e)</font></i>", ['legor', 'legere / legeris', 'legitur', 'legimur', 'legimini', 'leguntur']), ("Imparfait<br/><i><font size='8'>j'étais lu(e)</font></i>", ['legebar', 'legebare / legebaris', 'legebatur', 'legebamur', 'legebamini', 'legebantur']), ("Parfait<br/><i><font size='8'>j'ai été lu(e)</font></i>", ['lectus sum', 'lectus es', 'lectus est', 'lecti sumus', 'lecti estis', 'lecti sunt']), ("Plus-que-parfait<br/><i><font size='8'>j'avais été lu(e)</font></i>", ['lectus eram', 'lectus eras', 'lectus erat', 'lecti eramus', 'lecti eratis', 'lecti erant']), ("Futur simple<br/><i><font size='8'>je serai lu(e)</font></i>", ['legar', 'legere / legeris', 'legetur', 'legemur', 'legemini', 'legentur']), ("Futur antérieur<br/><i><font size='8'>j'aurai été lu(e)</font></i>", ['lectus ero', 'lectus eris', 'lectus erit', 'lecti erimus', 'lecti eritis', 'lecti erunt'])], 'SUBJONCTIF': [("Présent<br/><i><font size='8'>que je sois lu(e)</font></i>", ['legar', 'legare / legaris', 'legatur', 'legamur', 'legamini', 'legantur']), ("Imparfait<br/><i><font size='8'>que je fusse lu(e)</font></i>", ['legerer', 'legerere / legereris', 'legeretur', 'legeremur', 'legeremini', 'legerentur']), ("Parfait<br/><i><font size='8'>que j'aie été lu(e)</font></i>", ['lectus sim', 'lectus sis', 'lectus sit', 'lecti simus', 'lecti sitis', 'lecti sint']), ("Plus-que-parfait<br/><i><font size='8'>que j'eusse été lu(e)</font></i>", ['lectus essem', 'lectus esses', 'lectus esset', 'lecti essemus', 'lecti essetis', 'lecti essent'])]}}

# Rubriques non personnelles par voix :
# (titre, [(label_ligne, forme, traduction_francaise_ou_None), ...])
EXTRA = {'voix active': [('IMPÉRATIF PRÉSENT', [('2e sg (tu)', 'lege', None), ('2e pl (vous)', 'legite', None)]), ('INFINITIF', [('Présent', 'legere', 'lire'), ('Parfait (passé)', 'legisse', 'avoir lu'), ('Futur', 'lecturus, -a, -um esse', 'être sur le point de lire')]), ('PARTICIPE', [('Présent', 'legens, legentis', 'lisant'), ('Futur', 'lecturus, -a, -um', 'sur le point de lire, devant lire'), ('Parfait', "— (n'existe pas)", None)]), ('SUPIN', [('Accusatif (but)', 'lectum', 'pour lire')])], 'voix passive': [('IMPÉRATIF PRÉSENT', [('2e sg (tu)', 'legere', None), ('2e pl (vous)', 'legimini', None)]), ('INFINITIF', [('Présent', 'legi', 'être lu(e)'), ('Parfait (passé)', 'lectum esse', 'avoir été lu(e)'), ('Futur', 'lectum iri', 'devoir être lu(e)')]), ('PARTICIPE', [('Présent', "— (n'existe pas)", None), ('Futur (gérondif)', 'legendus, -a, -um', 'devant être lu(e)'), ('Parfait', 'lectus, -a, -um', 'lu(e), ayant été lu(e)')]), ('SUPIN', [('Ablatif', 'lectu', 'à être lu(e) (ex. facilis lectu)')])]}

# Notes de bas de page (page passif)
NOTES = ["Parfait, plus-que-parfait, futur antérieur (passif) : participe lectus, -a, -um + sum/eram/ero/sim/essem. L'accord se fait avec le sujet (lecta sum, lectae estis, etc.).", '2e sg. des temps simples du passif : les deux variantes existent (legere = legeris ; legebare = legebaris ; legere = legeris ; legare = legaris ; legerere = legereris).', "3e pl. de l'indicatif parfait actif : legerunt, avec la variante « longue » « legere » (fréquente en poésie).", 'Radical du supin « lect- » : lectus, lecturus, lectum, lectu ; gérondif « legendus, -a, -um » (variante rare « legundus »). Le parfait « legi » compte aussi les homographies avec le présent : « legi » (infinitif passif), « legit », « legimus », « legistis » (présent et parfait).', 'Formes vérifiées le 16 nov. 2026 sur le Wiktionnaire latin, entrée « lego » (en.wiktionary.org) et la table de conjugaison du Wiktionnaire francophone (fr.wiktionary.org, Conjugaison:latin/lego).']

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
    story.append(Paragraph("<b>Conjugaison latine complète — lego, legere, legi, lectum</b>", sty["title"]))
    story.append(Paragraph("« recueillir ; lire » — 3e conjugaison — Indicatif &amp; Subjonctif, actif &amp; passif", sty["verb"]))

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
