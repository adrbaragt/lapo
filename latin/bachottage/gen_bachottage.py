#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Génère des fiches de révision de déclinaison (noms, adjectifs, pronoms)
à partir du corpus du bachottage.

Deux types de fiches, chacune sur 2 pages A4 :
  Page 1 : 30 questions en 2 colonnes de 15, réparties sur toute la hauteur
  Page 2 : la correction des 30 questions

Type "direct"   : on donne le lemme + le cas + le nombre (+ le genre pour
                  les adjectifs/pronoms) ; l'étudiant donne la forme.
    ex.  "rosa — accusatif, singulier"        ->  "rosam"
         "doctior — génitif, singulier, masculin" -> "doctioris"

Type "reverse" : on donne une forme ; l'étudiant donne le mot (lemme),
                  le cas, le nombre et le genre (toutes les possibilités).
    ex.  "rosam"  ->  "rosa — accusatif, singulier"
         "manus"  ->  "manus — nom./voc./acc./gén. sg. + nom./voc./acc. pl."

Les formes sont écrites SANS macrons (convention v2+ du bachottage).

DONNÉES : v5 (source de vérité = bachottage_rempli_v5.pdf) — erreurs v4
réparées (bonus abl. sg. fém. = bona, vetus sg. sur le radical veter-,
quis neutre = quid, idem pl. fém. = eaedem/easdem) et formes rares
archaïques supprimées (mare abl. sg. « mare », domus « domi/domorum/
domus pl. », vis « vis pl./virium… »). Cellules vides = forme inexistante
(voc. de hic/haec/hoc absent ; vis gén./dat. sg. absents).
Données synchronisées avec fill_v6.py.

Usage:
    python3 gen_bachottage.py                 # direct + reverse, série 1-5
    python3 gen_bachottage.py --direct        # direct seulement
    python3 gen_bachottage.py --reverse 1 2   # reverse, séries 1 et 2
    python3 gen_bachottage.py --all 1         # les deux, série 1 seulement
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

OUTPUT_DIR = "/home/hermes/nasdcsr/CTR/CI/DCSR/abarenco/default/D2c/hermes/lapo/latin/bachottage"
OUT_DIR = OUTPUT_DIR  # surchargeable via --out

# ─────────────────────────────────────────────────────────────────────
# Données de déclinaison — v6 (source de vérité : fill_v7.py /
# bachottage_rempli_v6.pdf) ; macrons retirés à l'affichage.
# Cellule = liste de possibilités ; possibilité = (radical, terminaison).
# Cellule None = forme inexistante.
#   NOUNS : 6 lignes (N V AC G D AB), chaque ligne {"sg": [...], "pl": [...]}
#   ADJS  : 12 lignes (sg N V AC G D AB puis pl N V AC G D AB),
#           chaque ligne {"m": [...], "f": [...], "n": [...]}
#   Une cellule = liste de possibilités ; possibilité = (radical, terminaison)
# ─────────────────────────────────────────────────────────────────────
TRANSL = {
 "rosa": "la rose",
 "puer": "le garçon",
 "manus": "la main",
 "mare": "la mer",
 "vir": "l'homme",
 "dies": "le jour",
 "corpus": "le corps",
 "urbs": "la ville",
 "domus": "la maison",
 "vis": "la force",
 "templum": "le temple",
 "civis": "le citoyen",
 "consul": "le consul",
 "ager": "le champ",
 "bonus": "bon",
 "fortis": "fort",
 "acer": "vif, aigu",
 "vetus": "vieux",
 "pulcher": "beau",
 "doctior": "plus savant",
 "hic": "ceci",
 "iste": "celui-ci",
 "is": "ce, il/elle",
 "qui": "qui, celui qui",
 "quis": "quelqu'un",
 "idem": "le/la même",
}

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

 'ager': [
   {"sg": [('ag', 'er')], "pl": [('agr', 'i')]},
   {"sg": [('ag', 'er')], "pl": [('agr', 'i')]},
   {"sg": [('agr', 'um')], "pl": [('agr', 'os')]},
   {"sg": [('agr', 'i')], "pl": [('agr', 'orum')]},
   {"sg": [('agr', 'o')], "pl": [('agr', 'is')]},
   {"sg": [('agr', 'o')], "pl": [('agr', 'is')]},
 ]
}

# ─── Adjectifs / pronoms (3 colonnes m/f/n) ─────────────────────────────────
ADJS = {}
ADJS['bonus'] = adj(
  ([('bon', 'us')], [('bon', 'a')], [('bon', 'um')]),
  ([('bon', 'e')], [('bon', 'a')], [('bon', 'um')]),
  ([('bon', 'um')], [('bon', 'am')], [('bon', 'um')]),
  ([('bon', 'i')], [('bon', 'ae')], [('bon', 'i')]),
  ([('bon', 'o')], [('bon', 'ae')], [('bon', 'o')]),
  ([('bon', 'o')], [('bon', 'a')], [('bon', 'o')]),
  ([('bon', 'i')], [('bon', 'ae')], [('bon', 'a')]),
  ([('bon', 'i')], [('bon', 'ae')], [('bon', 'a')]),
  ([('bon', 'os')], [('bon', 'as')], [('bon', 'a')]),
  ([('bon', 'orum')], [('bon', 'arum')], [('bon', 'orum')]),
  ([('bon', 'is')], [('bon', 'is')], [('bon', 'is')]),
  ([('bon', 'is')], [('bon', 'is')], [('bon', 'is')]))

ADJS['fortis'] = adj(
  ([('fort', 'is')], [('fort', 'is')], [('fort', 'e')]),
  ([('fort', 'is')], [('fort', 'is')], [('fort', 'e')]),
  ([('fort', 'em')], [('fort', 'em')], [('fort', 'e')]),
  ([('fort', 'is')], [('fort', 'is')], [('fort', 'is')]),
  ([('fort', 'i')], [('fort', 'i')], [('fort', 'i')]),
  ([('fort', 'i')], [('fort', 'i')], [('fort', 'i')]),
  ([('fort', 'es')], [('fort', 'es')], [('fort', 'ia')]),
  ([('fort', 'es')], [('fort', 'es')], [('fort', 'ia')]),
  ([('fort', 'es')], [('fort', 'es')], [('fort', 'ia')]),
  ([('fort', 'ium')], [('fort', 'ium')], [('fort', 'ium')]),
  ([('fort', 'ibus')], [('fort', 'ibus')], [('fort', 'ibus')]),
  ([('fort', 'ibus')], [('fort', 'ibus')], [('fort', 'ibus')]))

ADJS['acer'] = adj(
  ([('acer', '')], [('acris', '')], [('acre', '')]),
  ([('acer', '')], [('acris', '')], [('acre', '')]),
  ([('acrem', '')], [('acrem', '')], [('acre', '')]),
  ([('acris', '')], [('acris', '')], [('acris', '')]),
  ([('acri', '')], [('acri', '')], [('acri', '')]),
  ([('acri', '')], [('acri', '')], [('acri', '')]),
  ([('acres', '')], [('acres', '')], [('acria', '')]),
  ([('acres', '')], [('acres', '')], [('acria', '')]),
  ([('acres', '')], [('acres', '')], [('acria', '')]),
  ([('acrium', '')], [('acrium', '')], [('acrium', '')]),
  ([('acribus', '')], [('acribus', '')], [('acribus', '')]),
  ([('acribus', '')], [('acribus', '')], [('acribus', '')]))

ADJS['vetus'] = adj(
  ([('vetus', '')], [('vetus', '')], [('vetus', '')]),
  ([('vetus', '')], [('vetus', '')], [('vetus', '')]),
  ([('veter', 'em')], [('veter', 'em')], [('vetus', '')]),
  ([('veter', 'is')], [('veter', 'is')], [('veter', 'is')]),
  ([('veter', 'i')], [('veter', 'i')], [('veter', 'i')]),
  ([('veter', 'e')], [('veter', 'e')], [('veter', 'e')]),
  ([('veter', 'es')], [('veter', 'es')], [('veter', 'a')]),
  ([('veter', 'es')], [('veter', 'es')], [('veter', 'a')]),
  ([('veter', 'es')], [('veter', 'es')], [('veter', 'a')]),
  ([('veter', 'um')], [('veter', 'um')], [('veter', 'um')]),
  ([('veter', 'ibus')], [('veter', 'ibus')], [('veter', 'ibus')]),
  ([('veter', 'ibus')], [('veter', 'ibus')], [('veter', 'ibus')]))

ADJS['pulcher'] = adj(
  ([('pulch', 'er')], [('pulch', 'ra')], [('pulch', 'rum')]),
  ([('pulch', 'er')], [('pulch', 'ra')], [('pulch', 'rum')]),
  ([('pulch', 'rum')], [('pulch', 'ram')], [('pulch', 'rum')]),
  ([('pulch', 'ri')], [('pulchra', 'e')], [('pulch', 'ri')]),
  ([('pulchr', 'o')], [('pulchra', 'e')], [('pulchr', 'o')]),
  ([('pulchr', 'o')], [('pulchra', '')], [('pulchr', 'o')]),
  ([('pulch', 'ri')], [('pulchr', 'ae')], [('pulch', 'ra')]),
  ([('pulch', 'ri')], [('pulchr', 'ae')], [('pulch', 'ra')]),
  ([('pulchr', 'os')], [('pulchr', 'as')], [('pulch', 'ra')]),
  ([('pulchr', 'orum')], [('pulchra', 'rum')], [('pulchr', 'orum')]),
  ([('pulchr', 'is')], [('pulchr', 'is')], [('pulchr', 'is')]),
  ([('pulchr', 'is')], [('pulchr', 'is')], [('pulchr', 'is')]))

ADJS['doctior'] = adj(
  ([('docti', 'or')], [('docti', 'or')], [('doct', 'ius')]),
  ([('docti', 'or')], [('docti', 'or')], [('doct', 'ius')]),
  ([('docti', 'orem')], [('docti', 'orem')], [('doct', 'ius')]),
  ([('docti', 'oris')], [('docti', 'oris')], [('docti', 'oris')]),
  ([('docti', 'ori')], [('docti', 'ori')], [('docti', 'ori')]),
  ([('docti', 'ore')], [('docti', 'ore')], [('docti', 'ore')]),
  ([('docti', 'ores')], [('docti', 'ores')], [('docti', 'ora')]),
  ([('docti', 'ores')], [('docti', 'ores')], [('docti', 'ora')]),
  ([('docti', 'ores')], [('docti', 'ores')], [('docti', 'ora')]),
  ([('docti', 'orum')], [('docti', 'orum')], [('docti', 'orum')]),
  ([('docti', 'oribus')], [('docti', 'oribus')], [('docti', 'oribus')]),
  ([('docti', 'oribus')], [('docti', 'oribus')], [('docti', 'oribus')]))

ADJS['hic'] = adj(
  ([('hic', '')], [('haec', '')], [('hoc', '')]),
  ([('hic', '')], [('haec', '')], [('hoc', '')]),
  ([('hunc', '')], [('hanc', '')], [('hoc', '')]),
  ([('huius', '')], [('huius', '')], [('huius', '')]),
  ([('huic', '')], [('huic', '')], [('huic', '')]),
  ([('hoc', '')], [('hac', '')], [('hoc', '')]),
  ([('hi', '')], [('hae', '')], [('haec', '')]),
  ([('hi', '')], [('hae', '')], [('haec', '')]),
  ([('hos', '')], [('has', '')], [('haec', '')]),
  ([('horum', '')], [('harum', '')], [('horum', '')]),
  ([('his', '')], [('his', '')], [('his', '')]),
  ([('his', '')], [('his', '')], [('his', '')]))

ADJS['iste'] = adj(
  ([('ist', 'e')], [('ist', 'a')], [('ist', 'ud')]),
  ([('ist', 'e')], [('ist', 'a')], [('ist', 'ud')]),
  ([('ist', 'um')], [('ist', 'am')], [('ist', 'ud')]),
  ([('istius', '')], [('istius', '')], [('istius', '')]),
  ([('isti', '')], [('isti', '')], [('isti', '')]),
  ([('ist', 'o')], [('ist', 'a')], [('ist', 'o')]),
  ([('isti', '')], [('istae', '')], [('ista', '')]),
  ([('isti', '')], [('istae', '')], [('ista', '')]),
  ([('istos', '')], [('istas', '')], [('ista', '')]),
  ([('istorum', '')], [('istarum', '')], [('istorum', '')]),
  ([('istis', '')], [('istis', '')], [('istis', '')]),
  ([('istis', '')], [('istis', '')], [('istis', '')]))

ADJS['is'] = adj(
  ([('is', '')], [('ea', '')], [('id', '')]),
  ([('is', '')], [('ea', '')], [('id', '')]),
  ([('eum', '')], [('eam', '')], [('id', '')]),
  ([('eius', '')], [('eius', '')], [('eius', '')]),
  ([('ei', '')], [('ei', '')], [('ei', '')]),
  ([('eo', '')], [('ea', '')], [('eo', '')]),
  ([('ei', ''), ('ii', '')], [('eae', '')], [('ea', '')]),
  ([('ei', '')], [('eae', '')], [('ea', '')]),
  ([('eos', '')], [('eas', '')], [('ea', '')]),
  ([('eorum', '')], [('earum', '')], [('eorum', '')]),
  ([('eis', ''), ('iis', '')], [('eis', '')], [('eis', '')]),
  ([('eis', ''), ('iis', '')], [('eis', '')], [('eis', '')]))

ADJS['qui'] = adj(
  ([('qui', '')], [('quae', '')], [('quod', '')]),
  ([('qui', '')], [('quae', '')], [('quod', '')]),
  ([('quem', '')], [('quam', '')], [('quod', '')]),
  ([('cuius', '')], [('cuius', '')], [('cuius', '')]),
  ([('cui', '')], [('cui', '')], [('cui', '')]),
  ([('quo', '')], [('qua', '')], [('quo', '')]),
  ([('qui', '')], [('quae', '')], [('quae', '')]),
  ([('qui', '')], [('quae', '')], [('quae', '')]),
  ([('quos', '')], [('quas', '')], [('quae', '')]),
  ([('quorum', '')], [('quarum', '')], [('quorum', '')]),
  ([('quibus', '')], [('quibus', '')], [('quibus', '')]),
  ([('quibus', '')], [('quibus', '')], [('quibus', '')]))

ADJS['quis'] = adj(
  ([('quis', '')], [('quae', '')], [('quid', '')]),
  ([('quis', '')], [('quae', '')], [('quid', '')]),
  ([('quem', '')], [('quam', '')], [('quid', '')]),
  ([('cuius', '')], [('cuius', '')], [('cuius', '')]),
  ([('cui', '')], [('cui', '')], [('cui', '')]),
  ([('quo', '')], [('qua', '')], [('quo', '')]),
  ([('qui', '')], [('quae', '')], [('quae', '')]),
  ([('qui', '')], [('quae', '')], [('quae', '')]),
  ([('quos', '')], [('quas', '')], [('quae', '')]),
  ([('quorum', '')], [('quarum', '')], [('quorum', '')]),
  ([('quibus', '')], [('quibus', '')], [('quibus', '')]),
  ([('quibus', '')], [('quibus', '')], [('quibus', '')]))

ADJS['idem'] = adj(
  ([('idem', '')], [('eadem', '')], [('idem', '')]),
  ([('idem', '')], [('eadem', '')], [('idem', '')]),
  ([('eundem', '')], [('eandem', '')], [('idem', '')]),
  ([('eius', 'dem')], [('eius', 'dem')], [('eius', 'dem')]),
  ([('ei', 'dem')], [('ei', 'dem')], [('ei', 'dem')]),
  ([('eo', 'dem')], [('ea', 'dem')], [('eo', 'dem')]),
  ([('ei', 'dem')], [('ea', 'edem')], [('ea', 'dem')]),
  ([('ei', 'dem')], [('ea', 'edem')], [('ea', 'dem')]),
  ([('eos', 'dem')], [('eas', 'dem')], [('ea', 'dem')]),
  ([('eor', 'umdem')], [('ea', 'rumdem')], [('eor', 'umdem')]),
  ([('eis', 'dem')], [('eis', 'dem')], [('eis', 'dem')]),
  ([('eis', 'dem')], [('eis', 'dem')], [('eis', 'dem')]))

# ---------------------------------------------------------------------------
# Géométrie
# ---------------------------------------------------------------------------
COMPACT = {"left":  {"sg": (89.2, 180.8),  "pl": (193.2, 284.8)},
           "right": {"sg": (331.2, 422.8), "pl": (445.2, 536.8)}}
STACKED = {"m": (89.2, 220.8), "f": (231.2, 362.8), "n": (373.2, 504.8)}
NOUN_ORDER = ["rosa","puer","manus","mare","vir","dies",
              "corpus","urbs","domus","vis","templum","civis",
              "consul","ager"]
ADJ_PAGES_ORDER = {2:["bonus"], 3:["fortis","acer"], 4:["vetus","pulcher"],
                   5:["doctior","Hic"], 6:["iste","is"], 7:["qui","quis"],
                   8:["idem"]}
COMPACT_PAGE_COUNTS = {0:6, 1:6, 2:2}


CASES = ["nominatif", "vocatif", "accusatif", "génitif", "datif", "ablatif"]
CASE_SHORT = {"nominatif": "nom.", "vocatif": "voc.", "accusatif": "acc.",
              "génitif": "gén.", "datif": "dat.", "ablatif": "abl."}
NUMBERS = ["singulier", "pluriel"]
NUM_SHORT = {"singulier": "sg.", "pluriel": "pl."}
GENRES = ["masculin", "féminin", "neutre"]
GEN_SHORT = {"masculin": "masc.", "féminin": "fém.", "neutre": "neut."}
GEN_KEY = {"masculin": "m", "féminin": "f", "neutre": "n"}

NOUN_NAMES = list(NOUNS.keys())
ADJ_NAMES = list(ADJS.keys())


def cell_forms(cell):
    """liste de (radical, terminaison) -> liste de formes complètes (sans macrons, dédupliquées).
    Une cellule vide (None/[]) = forme inexistante (ex. vocatif de hic/haec/hoc)."""
    out = []
    if not cell:
        return out
    for a, b in cell:
        f = strip_d(a + b)
        if f not in out:
            out.append(f)
    return out


# ── Pools de questions ────────────────────────────────────────────────

def build_direct_pool():
    """Combinaisons (lemme, type, case_idx, num_idx, genre|None)."""
    pool = []
    for name in NOUN_NAMES:
        for ci in range(6):
            for numi in range(2):
                # v6 : cellules sans forme (None) exclues (ex. vis pl./voc. sg.)
                if cell_forms(NOUNS[name][ci]["sg" if numi == 0 else "pl"]):
                    pool.append((name, "noun", ci, numi, None))
    for name in ADJ_NAMES:
        for ci in range(6):
            for numi in range(2):
                for g in GENRES:
                    row = ADJS[name][numi * 6 + ci]
                    if cell_forms(row[GEN_KEY[g]]):
                        pool.append((name, "adj", ci, numi, g))
    return pool


DIRECT_POOL = build_direct_pool()


def direct_answer(combo):
    name, kind, ci, numi, g = combo
    if kind == "noun":
        return ", ".join(cell_forms(NOUNS[name][ci]["sg" if numi == 0 else "pl"]))
    row = ADJS[name][numi * 6 + ci]
    return ", ".join(cell_forms(row[GEN_KEY[g]]))


def build_reverse_pool():
    """forme -> liste d'analyses (lemme, case_idx, num_idx, genre|None)."""
    map_ = {}
    for name in NOUN_NAMES:
        for ci in range(6):
            for numi in range(2):
                for form in cell_forms(NOUNS[name][ci]["sg" if numi == 0 else "pl"]):
                    map_.setdefault(form, []).append((name, ci, numi, None))
    for name in ADJ_NAMES:
        for ci in range(6):
            for numi in range(2):
                row = ADJS[name][numi * 6 + ci]
                for g in GENRES:
                    for form in cell_forms(row[GEN_KEY[g]]):
                        map_.setdefault(form, []).append((name, ci, numi, g))
    return map_


REVERSE_MAP = build_reverse_pool()

_SORT = {g: i for i, g in enumerate(GENRES)}


def reverse_answer(form):
    """texte multi-lignes : lemme — cas, nombre[, genre], toutes les possibilités."""
    analyses = REVERSE_MAP[form]
    keyf = lambda a: (a[0], a[2], a[1], _SORT.get(a[3], 9))
    lines = []
    for name, ci, numi, g in sorted(analyses, key=keyf):
        parts = [name.lower(), CASE_SHORT[CASES[ci]], NUM_SHORT[NUMBERS[numi]]]
        if g:
            parts.append(GEN_SHORT[g])
        lines.append(" ".join(parts))
    return "<br/>".join(lines)


def direct_question_text(combo):
    name, kind, ci, numi, g = combo
    parts = [CASES[ci], NUMBERS[numi]]
    if g:
        parts.append(g)
    return name.lower(), ", ".join(parts)


# ── Génération des questions ──────────────────────────────────────────

def build_direct_questions(rng, count=30):
    pool = DIRECT_POOL[:]
    rng.shuffle(pool)
    return pool[:count]


def build_reverse_questions(rng, count=30):
    """15 formes de noms + 15 formes d'adjectifs/pronoms (toutes distinctes)."""
    noun_forms = [f for f in REVERSE_MAP if all(a[3] is None for a in REVERSE_MAP[f])]
    adj_forms = [f for f in REVERSE_MAP if any(a[3] is not None for a in REVERSE_MAP[f])]
    half = count // 2
    qs = rng.sample(noun_forms, half) + rng.sample(adj_forms, count - half)
    rng.shuffle(qs)
    return qs


# ── Page 1 : Canvas (questions) ───────────────────────────────────────
# Origine PDF en bas-gauche, y croît vers le haut.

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
    lm = 2 * cm
    tm = 1.8 * cm
    bm = 1.8 * cm
    gap = 1 * cm
    col_w = (pw - 2 * lm - gap) / 2.0
    x_left = lm
    x_right = lm + col_w + gap

    page1_header(c, pw, ph, tm,
                 "Exercice de déclinaisons — noms, adjectifs, pronoms",
                 "Lemme, cas, nombre (et genre) donnés : écrivez la forme",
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
                 "Exercice de reconnaissance de formes — inverse",
                 "Forme donnée : donnez le mot, le cas, le nombre et le genre",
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


LEGEND = ("masc. = masculin, fém. = féminin, neut. = neutre, "
          "nom./voc./acc./gén./dat./abl. = nominatif/vocatif/accusatif/génitif/datif/ablatif, "
          "sg./pl. = singulier/pluriel")


def build_answer_direct(questions, series_num, output, scale=1.0):
    temp = output.replace(".pdf", "_tmp_a.pdf")
    doc = SimpleDocTemplate(temp, pagesize=A4,
                            leftMargin=2 * cm, rightMargin=2 * cm,
                            topMargin=1.5 * cm, bottomMargin=1.5 * cm)
    sty = make_answer_styles(scale)
    story = []
    story.append(Paragraph("<b>Correction — Série n°%d</b>" % series_num, sty["title"]))
    story.append(Paragraph("Déclinaisons — noms, adjectifs et pronoms. %s" % LEGEND,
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
    story.append(Paragraph("Reconnaissance de formes (inverse). %s" % LEGEND,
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
    rng = random.Random(series_num * 42 + 7)
    questions = build_direct_questions(rng, 30)
    output = os.path.join(OUT_DIR, "direct_bachottage_%d.pdf" % series_num)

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
    print("  direct_bachottage_%d.pdf -> 2 pages" % series_num)
    return output


def gen_reverse(series_num):
    rng = random.Random(series_num * 99 + 13)
    questions = build_reverse_questions(rng, 30)
    output = os.path.join(OUT_DIR, "reverse_bachottage_%d.pdf" % series_num)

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
    print("  reverse_bachottage_%d.pdf -> 2 pages" % series_num)
    return output


def main():
    parser = argparse.ArgumentParser(description="Génère les fiches de révision bachottage")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--direct", nargs="*", type=int, default=None,
                       help="Fiches directes (défaut : séries 1-5)")
    group.add_argument("--reverse", nargs="*", type=int, default=None,
                       help="Fiches inverses (défaut : séries 1-5)")
    group.add_argument("--all", nargs="*", type=int, default=None,
                       help="Les deux types (défaut : séries 1-5)")
    parser.add_argument("--out", default=None, metavar="DIR",
                        help="Répertoire de sortie (défaut : OUTPUT_DIR).")
    args = parser.parse_args()

    global OUT_DIR
    if args.out:
        OUT_DIR = args.out
        os.makedirs(OUT_DIR, exist_ok=True)

    def nums(val):
        return range(1, 6) if val is None or len(val) == 0 else val

    if args.direct is not None:
        print("Fiches directes :")
        for n in nums(args.direct):
            gen_direct(n)
    if args.reverse is not None:
        print("\nFiches inverses :")
        for n in nums(args.reverse):
            gen_reverse(n)
    if args.all is not None:
        print("Fiches (directes + inverses) :")
        for n in nums(args.all):
            gen_direct(n)
            gen_reverse(n)

    print("\nPDFs du répertoire :")
    for f in sorted(glob.glob(os.path.join(OUTPUT_DIR, "direct_bachottage_*.pdf"))) + \
            sorted(glob.glob(os.path.join(OUTPUT_DIR, "reverse_bachottage_*.pdf"))):
        print("  %s" % os.path.basename(f))
    print("Terminé.")


if __name__ == "__main__":
    main()
