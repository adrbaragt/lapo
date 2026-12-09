#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Contrôle qualité des dico_latin_forum{9,10}.json contre le lexique
standardisé (voc_forum{9,10}_clean.pdf), par appariement forme + traduction :
 - entrées introuvables dans le manuel / lignes du manuel non reprises ;
 - désaccords de traduction ;
 - « type » (nature grammaticale) comparé à la section du manuel
   (Noms/Adjectifs/Verbes/Adverbes/Prépositions/Conjonctions/Interrogatifs/
   Nombres).

Le lexique standardisé étant une transcription des scans du manuel
(voc-forum9/10.pdf), une divergence n'est une erreur que si le SCAN le
confirme : la liste EXEMPT documente les écarts jugés corrects après
relecture des pages scannées (choix de curation ou sous-lignes « famille
lexicale » du manuel). Voir l'historique git pour la vérification (2026-12-09 :
socius, socii, m. / Graecus, -i, m. / dext(e)ra, -ae, f. étaient des noms
classés « adjectif », hérités du bloc Adjectifs du manuel — corrigés depuis ;
les emplois substantivés bona/boni/multi/nostri/propinqui restent « adjectif »,
comme dans le manuel).

Usage (même environnement que les générateurs, pypdf requis) :
  python3 audit_vocabulaire.py
"""
import json, os, re, sys, unicodedata
from pypdf import PdfReader

HERE = os.path.dirname(os.path.abspath(__file__))
ANNEES = {
    "9e":  ("dico_latin_forum9.json",  "voc_forum9_clean.pdf"),
    "10e": ("dico_latin_forum10.json", "voc_forum10_clean.pdf"),
}
SECTIONS = {
    "Noms": "nom", "Adjectifs": "adjectif", "Verbes": "verbe",
    "Adverbes": "adverbe", "Adverbe": "adverbe", "Prépositions": "préposition",
    "Préposition": "préposition", "Conjonctions": "conjonction",
    "Subordonnant": "conjonction", "Interrogatifs": "interrogatif",
    "Nombres — cardinaux": "nombre", "Nombres — ordinaux": "nombre",
    "Locutions": "locutions",
}
SKIP = re.compile(r"^(### PAGE|Vocabulaire latin|p\. ?\d+\b|Latin|Français)$")

# Écarts documentés, acceptés : (année, forme) -> motif
EXEMPT = {
    ("10e", "gratias agere (+ dat.)"):    "locution (curatée), le manuel la range sous Verbes",
    ("10e", "iter facere (per + acc.)"):  "locution (curatée), le manuel la range sous Noms",
    ("10e", "memoria tenere + acc."):     "locution (curatée), le manuel la range sous Verbes",
    ("10e", "poenas dare"):               "locution (curatée), le manuel la range sous Noms",
    ("10e", "rationem habere"):           "locution (curatée), le manuel la range sous Noms",
    ("10e", "vitam agere"):               "locution (curatée), le manuel la range sous Verbes",
    ("10e", "injuria (adverbe)"):         "le manuel imprime cette adv. en sous-ligne du nom injuria",
    ("10e", "socius, socii, m."):         "sous-ligne Noms d'une famille lexicale du bloc Adjectifs (scan p.28) — corrigé en nom",
    ("10e", "Graecus, -i, m."):           "sous-ligne Noms d'une famille lexicale du bloc Adjectifs (scan p.39) — corrigé en nom",
    ("10e", "dext(e)ra, -ae, f."):        "sous-ligne Noms d'une famille lexicale du bloc Adjectifs (scan p.45) — corrigé en nom",
}


def norm(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return "".join(c for c in s.lower() if c.isalnum())


def pdf_pairs(pdf_path):
    """[(section_type, latin, fr)] — les lignes latin/fr alternate après chaque
    en-tête de colonne « Français »."""
    text_lines = []
    for page in PdfReader(pdf_path).pages:
        text_lines += (page.extract_text() or "").splitlines()
    out, section, pend, started = [], None, None, False
    for raw in text_lines:
        l = raw.strip()
        if not l:
            started = False; continue
        if l in SECTIONS:
            section, started, pend = SECTIONS[l], False, None; continue
        if SKIP.match(l):
            started = (l.replace(" ", "").startswith("p.") and False) or l == "Français"
            if l.startswith("p."): started = False
            pend = None; continue
        if l.startswith("Forum ") or l.startswith("Vocabulaire "):
            started = False; continue
        if not started:
            continue
        if l.startswith("En latin"):   # note de bas de page (pas une entrée)
            continue
        if pend is None:
            pend = l
        else:
            out.append((section, pend, l)); pend = None
    return out


def main():
    souci = 0
    for annee, (jfile, pfile) in ANNEES.items():
        data = json.load(open(os.path.join(HERE, jfile), encoding="utf-8"))
        ent = data["entrees"]
        pairs = pdf_pairs(os.path.join(HERE, pfile))
        idx = {}
        for s, la, fr in pairs:
            idx.setdefault(norm(la), []).append([s, la, fr, False])
        print(f"===== {annee}: JSON {len(ent)} entrées | manuel {len(pairs)} lignes =====")
        nbad = nmiss = nexempt = 0
        for e in ent:
            f = e.get("forme") or e.get("lemme")
            cands = [c for c in idx.get(norm(f), []) if not c[3]]
            if not cands:
                nmiss += 1
                print(f"  INTROUVABLE [{e['type']}] {f!r} -> {e['traduction_fr']!r}")
                continue
            c = cands[0]; c[3] = True
            if c[0] != e["type"]:
                motif = EXEMPT.get((annee, f))
                if motif:
                    nexempt += 1
                else:
                    nbad += 1
                    print(f"  TYPE [{e['type']} ≠ {c[0]}] {c[1]} -> {e['traduction_fr']!r}"
                          f"  (manuel : {c[2]!r})")
            elif norm(e["traduction_fr"]) != norm(c[2]):
                print(f"  TRAD [{e['type']}] {c[1]}: JSON {e['traduction_fr']!r}"
                      f" vs manuel {c[2]!r}")
        unused = [c for v in idx.values() for c in v if not c[3]]
        for s, la, fr, _ in unused:
            # le manuel cite certaines formes deux fois (p. ex. « a / ab » p.15 et p.19)
            key = norm(la)
            if any(norm(e.get("forme") or e.get("lemme") or "") == key for e in ent):
                print(f"  (note) double mention du manuel : {la}")
            else:
                souci += 1
                print(f"  NON REPRIS [{s}] {la} -> {fr}")
        print(f"  -> {nbad} type(s) erroné(s), {nmiss} introuvable(s), "
              f"{nexempt} écart(s) documenté(s)\n")
        souci += nbad + nmiss
    print("✔ audit conforme" if souci == 0 else f"✘ {souci} point(s) à traiter")
    sys.exit(0 if souci == 0 else 1)


if __name__ == "__main__":
    main()
