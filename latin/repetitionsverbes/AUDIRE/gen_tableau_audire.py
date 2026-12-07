#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Génère conjugaison_audire_complet.pdf — tableau complet de conjugaison
latine pour AUDIRE (page 1 : formes actives, page 2 : formes passives).

Formes vérifiées le 16 nov. 2026 sur le Wiktionnaire latin (en.wiktionary.org)
et la table de conjugaison du Wiktionnaire francophone (fr.wiktionary.org).
Usage : python3 gen_tableau_audire.py [repertoire_sortie]  (défaut : repertoire du script)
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
OUTPUT = os.path.join(BASE_DIR, "conjugaison_audire_complet.pdf")

PERS = ["je", "tu", "il/elle", "nous", "vous", "ils/elles"]

# data[voice][mood] = [(nom_du_temps, [6 formes]), ...]  (forme indexee par personne)
DATA = {'voix active': {'INDICATIF': [("Présent<br/><i><font size='8'>j'entends</font></i>", ['audio', 'audis', 'audit', 'audimus', 'auditis', 'audiunt']), ("Imparfait<br/><i><font size='8'>j'entendais</font></i>", ['audiebam', 'audiebas', 'audiebat', 'audiebamus', 'audiebatis', 'audiebant']), ("Parfait<br/><i><font size='8'>j'ai entendu</font></i>", ['audivi', 'audivisti', 'audivit', 'audivimus', 'audivistis', 'audiverunt / audivere']), ("Plus-que-parfait<br/><i><font size='8'>j'avais entendu</font></i>", ['audiveram', 'audiveras', 'audiverat', 'audiveramus', 'audiveratis', 'audiverant']), ("Futur simple<br/><i><font size='8'>j'entendrai</font></i>", ['audiam', 'audies', 'audiet', 'audiemus', 'audietis', 'audient']), ("Futur antérieur<br/><i><font size='8'>j'aurai entendu</font></i>", ['audivero', 'audiveris', 'audiverit', 'audiverimus', 'audiveritis', 'audiverint'])], 'SUBJONCTIF': [("Présent<br/><i><font size='8'>que j'entende</font></i>", ['audiam', 'audias', 'audiat', 'audiamus', 'audiatis', 'audiant']), ("Imparfait<br/><i><font size='8'>que j'entendisse</font></i>", ['audirem', 'audires', 'audiret', 'audiremus', 'audiretis', 'audirent']), ("Parfait<br/><i><font size='8'>que j'aie entendu</font></i>", ['audiverim', 'audiveris', 'audiverit', 'audiverimus', 'audiveritis', 'audiverint']), ("Plus-que-parfait<br/><i><font size='8'>que j'eusse entendu</font></i>", ['audivissem', 'audivisses', 'audivisset', 'audivissemus', 'audivissetis', 'audivissent'])]}, 'voix passive': {'INDICATIF': [("Présent<br/><i><font size='8'>je suis entendu(e)</font></i>", ['audior', 'audire / audiris', 'auditur', 'audimur', 'audimini', 'audiuntur']), ("Imparfait<br/><i><font size='8'>j'étais entendu(e)</font></i>", ['audiebar', 'audiebare / audiebaris', 'audiebatur', 'audiebamur', 'audiebamini', 'audiebantur']), ("Parfait<br/><i><font size='8'>j'ai été entendu(e)</font></i>", ['auditus sum', 'auditus es', 'auditus est', 'auditi sumus', 'auditi estis', 'auditi sunt']), ("Plus-que-parfait<br/><i><font size='8'>j'avais été entendu(e)</font></i>", ['auditus eram', 'auditus eras', 'auditus erat', 'auditi eramus', 'auditi eratis', 'auditi erant']), ("Futur simple<br/><i><font size='8'>je serai entendu(e)</font></i>", ['audiar', 'audiere / audieris', 'audietur', 'audiemur', 'audiemini', 'audientur']), ("Futur antérieur<br/><i><font size='8'>j'aurai été entendu(e)</font></i>", ['auditus ero', 'auditus eris', 'auditus erit', 'auditi erimus', 'auditi eritis', 'auditi erunt'])], 'SUBJONCTIF': [("Présent<br/><i><font size='8'>que je sois entendu(e)</font></i>", ['audiar', 'audiare / audiaris', 'audiatur', 'audiamur', 'audiamini', 'audiantur']), ("Imparfait<br/><i><font size='8'>que je fusse entendu(e)</font></i>", ['audirer', 'audirere / audireris', 'audiretur', 'audiremur', 'audiremini', 'audirentur']), ("Parfait<br/><i><font size='8'>que j'aie été entendu(e)</font></i>", ['auditus sim', 'auditus sis', 'auditus sit', 'auditi simus', 'auditi sitis', 'auditi sint']), ("Plus-que-parfait<br/><i><font size='8'>que j'eusse été entendu(e)</font></i>", ['auditus essem', 'auditus esses', 'auditus esset', 'auditi essemus', 'auditi essetis', 'auditi essent'])]}}

# Rubriques non personnelles par voix :
# (titre, [(label_ligne, forme, traduction_francaise_ou_None), ...])
EXTRA = {'voix active': [('IMPÉRATIF PRÉSENT', [('2e sg (tu)', 'audi', None), ('2e pl (vous)', 'audite', None)]), ('INFINITIF', [('Présent', 'audire', 'entendre'), ('Parfait (passé)', 'audivisse', 'avoir entendu'), ('Futur', 'auditurus, -a, -um esse', 'être sur le point de entendre')]), ('PARTICIPE', [('Présent', 'audiens, audientis', 'entendant'), ('Futur', 'auditurus, -a, -um', 'sur le point de entendre, devant entendre'), ('Parfait', "— (n'existe pas)", None)]), ('SUPIN', [('Accusatif (but)', 'auditum', 'pour entendre')])], 'voix passive': [('IMPÉRATIF PRÉSENT', [('2e sg (tu)', 'audire', None), ('2e pl (vous)', 'audimini', None)]), ('INFINITIF', [('Présent', 'audiri', 'être entendu(e)'), ('Parfait (passé)', 'auditum esse', 'avoir été entendu(e)'), ('Futur', 'auditum iri', 'devoir être entendu(e)')]), ('PARTICIPE', [('Présent', "— (n'existe pas)", None), ('Futur (gérondif)', 'audiendus, -a, -um', 'devant être entendu(e)'), ('Parfait', 'auditus, -a, -um', 'entendu(e), ayant été entendu(e)')]), ('SUPIN', [('Ablatif', 'auditu', 'à être entendu(e) (ex. iucundus auditu)')])]}

# Notes de bas de page (page passif)
NOTES = ["Parfait, plus-que-parfait, futur antérieur (passif) : participe auditus, -a, -um + sum/eram/ero/sim/essem. L'accord se fait avec le sujet (audita sum, auditae estis, etc.).", '2e sg. des temps simples du passif : les deux variantes existent (audire = audiris ; audiebare = audiebaris ; audiere = audieris ; audiare = audiaris ; audirere = audireris).', "3e pl. de l'indicatif parfait actif : audiverunt, avec la variante « longue » « audivere » (fréquente en poésie).", "Le parfait « audivi » est régulier (une variante syncopée poétique existe). Attention aux confusions sans macrons : « audient » (3e pl. futur indicatif) et « audiant » (3e pl. présent du subjonctif) sont des formes distinctes ; l'imparfait passif est « audiebar » (le Wiktionnaire fr affiche une coquille « audebar », rectifiée par Cactus2000 et Dicolatin).", 'Formes vérifiées le 16 nov. 2026 sur le Wiktionnaire latin, entrée « audio » (en.wiktionary.org) et la table de conjugaison du Wiktionnaire francophone (fr.wiktionary.org, Conjugaison:latin/audio).']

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
    story.append(Paragraph("<b>Conjugaison latine complète — audio, audire, audivi, auditum</b>", sty["title"]))
    story.append(Paragraph("« entendre, écouter » — 4e conjugaison — Indicatif &amp; Subjonctif, actif &amp; passif", sty["verb"]))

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
