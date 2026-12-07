#!/usr/bin/env python3
"""fill_v9.py — genere bachottage_rempli_v9.pdf a partir de bachottage_clean.pdf.

Remplissage "bachottage" : reponses en ROUGE (#B80000, Liberation Serif 10 pt),
radical en GRAS + terminaison en romain ; variantes alternatives separees par ", ".

Rappel imprime en tete de page 1 :
"VOUS POUVEZ ABREGER EN METTANT LA FIN DU RADICAL ET LA TERMINAISON."

Iteration v9 (produit bachottage_rempli_v9.pdf) :
  - idem, nominatif pluriel masculin : eidem, iidem ;
  - idem, datif ET ablatif pluriels : eisdem, iisdem aux trois genres
    (formes Wiktionnaire iīdem / iīsdem / eīsdem, sans macrons ici).

Iteration v8 (avait produit bachottage_rempli_v7.pdf, puis v8) :
  - donnees v7 (pluriel de vis restaure : vires / virium / viris / viribus) ;
  - vocatif SUPPRIME pour les PRONOMS (hic, iste, is, qui, quis, idem) :
    les pronoms latins n'ont pas de vocatif ;
  - domus, genetif pluriel : domuum, domorum ;
  - is/ea/id, datif ET ablatif pluriels : eis, iis aux trois genres ;
    nominatif pluriel masculin : ei, ii.
  Les adjectifs conservent leur vocatif (ex. doctior, bone).

Script cree le 2026-11-01 (remplacant fill_v8.py,
reconstruit le 2026-10-31 apres la purge du repertoire scratch de Hermes
qui contenait l'original (sessions 2026-09-27 -> 2026-10-09, id 20260927_212234_5a439f).
Geometrie et spans recalibres sur le PDF officiel bachottage_rempli_v7.pdf.
Convention de noms : fill_vN.py genere bachottage_rempli_v(N-1).pdf.

Ne pas editer le PDF a la main : modifier les donnees ci-dessous, re-executer,
puis controler avec --check.

Usage :
    python3 fill_v9.py                  # -> bachottage_rempli_v7.pdf (dossier du script)
    python3 fill_v9.py --out OUT.pdf    # autre destination
    python3 fill_v9.py --check          # recompare au PDF officiel, mot a mot
"""
import argparse
import os

import pymupdf as fitz

BASE = os.path.dirname(os.path.abspath(__file__))
CLEAN = os.path.join(BASE, "bachottage_clean.pdf")
OUT_DEFAULT = os.path.join(BASE, "bachottage_rempli_v9.pdf")

TTF_DIR = "/usr/share/fonts/liberation-serif"
TTF_R = os.path.join(TTF_DIR, "LiberationSerif-Regular.ttf")
TTF_B = os.path.join(TTF_DIR, "LiberationSerif-Bold.ttf")
TTF_I = os.path.join(TTF_DIR, "LiberationSerif-Italic.ttf")

RED = (0xB8 / 255, 0, 0)
GREY = (0x40 / 255, 0x40 / 255, 0x40 / 255)
DARK = (0x1A / 255, 0x1A / 255, 0x1A / 255)

F_BOLD = fitz.Font(fontfile=TTF_B)
F_REG = fitz.Font(fontfile=TTF_R)
F_ITA = fitz.Font(fontfile=TTF_I)

# ----------------------------------------------------------------- mises en page

# Un tableau par (page, x_titre, y_titre, titre_affiche, type, cle_donnees).
# type "c" = compact 2 colonnes (sg | pl), x titre 58 (gauche) ou 300 (droite) ;
# type "s" = empile 3 colonnes (m | f | n), bloc singulier puis bloc pluriel.
TABLES = [(0, 58, 185, '1) rosa', 'c', 'rosa'),
 (0, 300, 185, '2) puer', 'c', 'puer'),
 (0, 58, 395, '3) manus', 'c', 'manus'),
 (0, 300, 395, '4) marē', 'c', 'mare'),
 (0, 58, 605, '5) vir', 'c', 'vir'),
 (0, 300, 605, '6) dies', 'c', 'dies'),
 (1, 58, 75, '7) corpus', 'c', 'corpus'),
 (1, 300, 75, '8) urbs', 'c', 'urbs'),
 (1, 58, 295, '9) domus', 'c', 'domus'),
 (1, 300, 295, '10) vis', 'c', 'vis'),
 (1, 58, 555, '11) templum', 'c', 'templum'),
 (1, 300, 555, '12) civis', 'c', 'civis'),
 (2, 58, 75, '13) consul', 'c', 'consul'),
 (2, 300, 75, '14) ager', 'c', 'ager'),
 (2, 60, 345, '15) bonus', 's', 'bonus'),
 (3, 60, 75, '16) fortis', 's', 'fortis'),
 (3, 60, 475, '17) acer', 's', 'acer'),
 (4, 60, 75, '18) vetus', 's', 'vetus'),
 (4, 60, 475, '19) pulcher', 's', 'pulcher'),
 (5, 60, 75, '20) doctior', 's', 'doctior'),
 (5, 60, 478, '21) Hic', 's', 'hic'),
 (6, 60, 75, '22) iste', 's', 'iste'),
 (6, 60, 475, '23) is', 's', 'is'),
 (7, 60, 75, '24) qui', 's', 'qui'),
 (7, 60, 475, '25) quis', 's', 'quis'),
 (8, 60, 75, '26) idem', 's', 'idem')]

# cle -> (glose francaise en italique, "n- decl. — genre")
GLOSS = {'rosa': ('la rose', '1re décl. — fém.'),
 'puer': ('le garçon', '2e décl. — masc.'),
 'manus': ('la main', '4e décl. — fém.'),
 'mare': ('la mer', '3e décl. — neut.'),
 'vir': ("l'homme", '2e décl. — masc.'),
 'dies': ('le jour', '5e décl. — fém.'),
 'corpus': ('le corps', '3e décl. — neut.'),
 'urbs': ('la ville', '3e décl. — fém.'),
 'domus': ('la maison', '4e décl. — fém.'),
 'vis': ('la force', '3e décl. — fém.'),
 'templum': ('le temple', '2e décl. — neut.'),
 'civis': ('le citoyen', '3e décl. — masc./fém.'),
 'consul': ('le consul', '3e décl. — masc.'),
 'ager': ('le champ', '2e décl. — masc.'),
 'bonus': ('bon', '1re/2e décl.'),
 'fortis': ('fort', '3e décl.'),
 'acer': ('vif, aigu', '3e décl.'),
 'vetus': ('vieux', '3e décl.'),
 'pulcher': ('beau', '1re/2e décl.'),
 'doctior': ('plus savant', 'comparatif (3e décl.)'),
 'hic': ('ceci', 'pron. démonstratif'),
 'iste': ('celui-ci', 'pron. démonstratif'),
 'is': ('ce, il/elle', 'pron. (3e décl.)'),
 'qui': ('qui, celui qui', 'pron. relatif'),
 'quis': ("quelqu'un", 'pron. interrogatif'),
 'idem': ('le/la même', 'pron. (is + -dem)')}

DOMUS_LOC = [("dom", "i")]  # locatif singulier, ligne "Loc" (domus uniquement)

# ----------------------------------------------------------------- donnees
# NOMS : 6 lignes par lemma (N, V, AC, G, D, AB) ; chaque ligne = {"sg": ..., "pl": ...}
#   - None            : cas inexistant (case laisser vide)
#   - [(rad, term), ...] : variantes ; chacune = (radical en gras, terminaison en romain)
NOUNS = {'rosa': [{'sg': [['ros', 'a']], 'pl': [['ros', 'ae']]},
          {'sg': [['ros', 'a']], 'pl': [['ros', 'ae']]},
          {'sg': [['ros', 'am']], 'pl': [['ros', 'as']]},
          {'sg': [['ros', 'ae']], 'pl': [['ros', 'arum']]},
          {'sg': [['ros', 'ae']], 'pl': [['ros', 'is']]},
          {'sg': [['ros', 'a']], 'pl': [['ros', 'is']]}],
 'puer': [{'sg': [['puer', '']], 'pl': [['puer', 'i']]},
          {'sg': [['puer', '']], 'pl': [['puer', 'i']]},
          {'sg': [['puer', 'um']], 'pl': [['puer', 'os']]},
          {'sg': [['puer', 'i']], 'pl': [['puer', 'orum']]},
          {'sg': [['puer', 'o']], 'pl': [['puer', 'is']]},
          {'sg': [['puer', 'o']], 'pl': [['puer', 'is']]}],
 'manus': [{'sg': [['man', 'us']], 'pl': [['man', 'us']]},
           {'sg': [['man', 'us']], 'pl': [['man', 'us']]},
           {'sg': [['man', 'um']], 'pl': [['man', 'us']]},
           {'sg': [['man', 'us']], 'pl': [['man', 'uum']]},
           {'sg': [['man', 'ui']], 'pl': [['man', 'ibus']]},
           {'sg': [['man', 'u']], 'pl': [['man', 'ibus']]}],
 'mare': [{'sg': [['mar', 'e']], 'pl': [['mar', 'ia']]},
          {'sg': [['mar', 'e']], 'pl': [['mar', 'ia']]},
          {'sg': [['mar', 'e']], 'pl': [['mar', 'ia']]},
          {'sg': [['mar', 'is']], 'pl': [['mar', 'ium']]},
          {'sg': [['mar', 'i']], 'pl': [['mar', 'ibus']]},
          {'sg': [['mar', 'i']], 'pl': [['mar', 'ibus']]}],
 'vir': [{'sg': [['vir', '']], 'pl': [['vir', 'i']]},
         {'sg': [['vir', '']], 'pl': [['vir', 'i']]},
         {'sg': [['vir', 'um']], 'pl': [['vir', 'os']]},
         {'sg': [['vir', 'i']], 'pl': [['vir', 'orum']]},
         {'sg': [['vir', 'o']], 'pl': [['vir', 'is']]},
         {'sg': [['vir', 'o']], 'pl': [['vir', 'is']]}],
 'dies': [{'sg': [['di', 'es']], 'pl': [['di', 'es']]},
          {'sg': [['di', 'es']], 'pl': [['di', 'es']]},
          {'sg': [['di', 'em']], 'pl': [['di', 'es']]},
          {'sg': [['di', 'ei']], 'pl': [['di', 'erum']]},
          {'sg': [['di', 'ei']], 'pl': [['di', 'ebus']]},
          {'sg': [['di', 'e']], 'pl': [['di', 'ebus']]}],
 'corpus': [{'sg': [['corp', 'us']], 'pl': [['corpor', 'a']]},
            {'sg': [['corp', 'us']], 'pl': [['corpor', 'a']]},
            {'sg': [['corp', 'us']], 'pl': [['corpor', 'a']]},
            {'sg': [['corpor', 'is']], 'pl': [['corpor', 'um']]},
            {'sg': [['corpor', 'i']], 'pl': [['corpor', 'ibus']]},
            {'sg': [['corpor', 'e']], 'pl': [['corpor', 'ibus']]}],
 'urbs': [{'sg': [['urb', 's']], 'pl': [['urb', 'es']]},
          {'sg': [['urb', 's']], 'pl': [['urb', 'es']]},
          {'sg': [['urb', 'em']], 'pl': [['urb', 'es']]},
          {'sg': [['urb', 'is']], 'pl': [['urb', 'ium']]},
          {'sg': [['urb', 'i']], 'pl': [['urb', 'ibus']]},
          {'sg': [['urb', 'e']], 'pl': [['urb', 'ibus']]}],
 'domus': [{'sg': [['dom', 'us']], 'pl': [['dom', 'us']]},
           {'sg': [['dom', 'us']], 'pl': [['dom', 'us']]},
           {'sg': [['dom', 'um']], 'pl': [['dom', 'os']]},
           {'sg': [['dom', 'us']], 'pl': [('dom', 'uum'), ('dom', 'orum')]},
           {'sg': [['dom', 'ui']], 'pl': [['dom', 'ibus']]},
           {'sg': [['dom', 'u']], 'pl': [['dom', 'ibus']]}],
 'vis': [{'sg': [['vi', 's']], 'pl': [['vir', 'es']]},
         {'sg': None, 'pl': [['vir', 'es']]},
         {'sg': [['vis', '']], 'pl': [['vir', 'es']]},
         {'sg': None, 'pl': [['viri', 'um']]},
         {'sg': None, 'pl': [['viri', 'bus']]},
         {'sg': [['vi', '']], 'pl': [['viri', 'bus']]}],
 'templum': [{'sg': [['templ', 'um']], 'pl': [['templ', 'a']]},
             {'sg': [['templ', 'um']], 'pl': [['templ', 'a']]},
             {'sg': [['templ', 'um']], 'pl': [['templ', 'a']]},
             {'sg': [['templ', 'i']], 'pl': [['templ', 'orum']]},
             {'sg': [['templ', 'o']], 'pl': [['templ', 'is']]},
             {'sg': [['templ', 'o']], 'pl': [['templ', 'is']]}],
 'civis': [{'sg': [['civ', 'is']], 'pl': [['civ', 'es']]},
           {'sg': [['civ', 'is']], 'pl': [['civ', 'es']]},
           {'sg': [['civ', 'em']], 'pl': [['civ', 'es']]},
           {'sg': [['civ', 'is']], 'pl': [['civ', 'ium']]},
           {'sg': [['civ', 'i']], 'pl': [['civ', 'ibus']]},
           {'sg': [['civ', 'e'], ['civ', 'i']], 'pl': [['civ', 'ibus']]}],
 'consul': [{'sg': [['consul', '']], 'pl': [['consul', 'es']]},
            {'sg': [['consul', '']], 'pl': [['consul', 'es']]},
            {'sg': [['consule', 'm']], 'pl': [['consul', 'es']]},
            {'sg': [['consul', 'is']], 'pl': [['consul', 'um']]},
            {'sg': [['consul', 'i']], 'pl': [['consul', 'ibus']]},
            {'sg': [['consule', '']], 'pl': [['consul', 'ibus']]}],
 'ager': [{'sg': [['ag', 'er']], 'pl': [['agr', 'i']]},
          {'sg': [['ag', 'er']], 'pl': [['agr', 'i']]},
          {'sg': [['agr', 'um']], 'pl': [['agr', 'os']]},
          {'sg': [['agr', 'i']], 'pl': [['agr', 'orum']]},
          {'sg': [['agr', 'o']], 'pl': [['agr', 'is']]},
          {'sg': [['agr', 'o']], 'pl': [['agr', 'is']]}]}

# ADJECTIFS ET PRONOMS : 12 lignes (sg N V AC G D AB, puis pl N V AC G D AB) ;
# chaque ligne = {"m": ..., "f": ..., "n": ...} (mêmes cellules qu'au-dessus).
# Lignes V (1 et 7) : None pour les pronoms — pas de vocatif en latin.
ADJS = {'bonus': [{'m': [['bon', 'us']], 'f': [['bon', 'a']], 'n': [['bon', 'um']]},
           {'m': [['bon', 'e']], 'f': [['bon', 'a']], 'n': [['bon', 'um']]},
           {'m': [['bon', 'um']], 'f': [['bon', 'am']], 'n': [['bon', 'um']]},
           {'m': [['bon', 'i']], 'f': [['bon', 'ae']], 'n': [['bon', 'i']]},
           {'m': [['bon', 'o']], 'f': [['bon', 'ae']], 'n': [['bon', 'o']]},
           {'m': [['bon', 'o']], 'f': [['bon', 'a']], 'n': [['bon', 'o']]},
           {'m': [['bon', 'i']], 'f': [['bon', 'ae']], 'n': [['bon', 'a']]},
           {'m': [['bon', 'i']], 'f': [['bon', 'ae']], 'n': [['bon', 'a']]},
           {'m': [['bon', 'os']], 'f': [['bon', 'as']], 'n': [['bon', 'a']]},
           {'m': [['bon', 'orum']], 'f': [['bon', 'arum']], 'n': [['bon', 'orum']]},
           {'m': [['bon', 'is']], 'f': [['bon', 'is']], 'n': [['bon', 'is']]},
           {'m': [['bon', 'is']], 'f': [['bon', 'is']], 'n': [['bon', 'is']]}],
 'fortis': [{'m': [['fort', 'is']], 'f': [['fort', 'is']], 'n': [['fort', 'e']]},
            {'m': [['fort', 'is']], 'f': [['fort', 'is']], 'n': [['fort', 'e']]},
            {'m': [['fort', 'em']], 'f': [['fort', 'em']], 'n': [['fort', 'e']]},
            {'m': [['fort', 'is']], 'f': [['fort', 'is']], 'n': [['fort', 'is']]},
            {'m': [['fort', 'i']], 'f': [['fort', 'i']], 'n': [['fort', 'i']]},
            {'m': [['fort', 'i']], 'f': [['fort', 'i']], 'n': [['fort', 'i']]},
            {'m': [['fort', 'es']], 'f': [['fort', 'es']], 'n': [['fort', 'ia']]},
            {'m': [['fort', 'es']], 'f': [['fort', 'es']], 'n': [['fort', 'ia']]},
            {'m': [['fort', 'es']], 'f': [['fort', 'es']], 'n': [['fort', 'ia']]},
            {'m': [['fort', 'ium']], 'f': [['fort', 'ium']], 'n': [['fort', 'ium']]},
            {'m': [['fort', 'ibus']], 'f': [['fort', 'ibus']], 'n': [['fort', 'ibus']]},
            {'m': [['fort', 'ibus']], 'f': [['fort', 'ibus']], 'n': [['fort', 'ibus']]}],
 'acer': [{'m': [['acer', '']], 'f': [['acris', '']], 'n': [['acre', '']]},
          {'m': [['acer', '']], 'f': [['acris', '']], 'n': [['acre', '']]},
          {'m': [['acrem', '']], 'f': [['acrem', '']], 'n': [['acre', '']]},
          {'m': [['acris', '']], 'f': [['acris', '']], 'n': [['acris', '']]},
          {'m': [['acri', '']], 'f': [['acri', '']], 'n': [['acri', '']]},
          {'m': [['acri', '']], 'f': [['acri', '']], 'n': [['acri', '']]},
          {'m': [['acres', '']], 'f': [['acres', '']], 'n': [['acria', '']]},
          {'m': [['acres', '']], 'f': [['acres', '']], 'n': [['acria', '']]},
          {'m': [['acres', '']], 'f': [['acres', '']], 'n': [['acria', '']]},
          {'m': [['acrium', '']], 'f': [['acrium', '']], 'n': [['acrium', '']]},
          {'m': [['acribus', '']], 'f': [['acribus', '']], 'n': [['acribus', '']]},
          {'m': [['acribus', '']], 'f': [['acribus', '']], 'n': [['acribus', '']]}],
 'vetus': [{'m': [['vetus', '']], 'f': [['vetus', '']], 'n': [['vetus', '']]},
           {'m': [['vetus', '']], 'f': [['vetus', '']], 'n': [['vetus', '']]},
           {'m': [['veter', 'em']], 'f': [['veter', 'em']], 'n': [['vetus', '']]},
           {'m': [['veter', 'is']], 'f': [['veter', 'is']], 'n': [['veter', 'is']]},
           {'m': [['veter', 'i']], 'f': [['veter', 'i']], 'n': [['veter', 'i']]},
           {'m': [['veter', 'e']], 'f': [['veter', 'e']], 'n': [['veter', 'e']]},
           {'m': [['veter', 'es']], 'f': [['veter', 'es']], 'n': [['veter', 'a']]},
           {'m': [['veter', 'es']], 'f': [['veter', 'es']], 'n': [['veter', 'a']]},
           {'m': [['veter', 'es']], 'f': [['veter', 'es']], 'n': [['veter', 'a']]},
           {'m': [['veter', 'um']], 'f': [['veter', 'um']], 'n': [['veter', 'um']]},
           {'m': [['veter', 'ibus']], 'f': [['veter', 'ibus']], 'n': [['veter', 'ibus']]},
           {'m': [['veter', 'ibus']], 'f': [['veter', 'ibus']], 'n': [['veter', 'ibus']]}],
 'pulcher': [{'m': [['pulch', 'er']], 'f': [['pulch', 'ra']], 'n': [['pulch', 'rum']]},
             {'m': [['pulch', 'er']], 'f': [['pulch', 'ra']], 'n': [['pulch', 'rum']]},
             {'m': [['pulch', 'rum']], 'f': [['pulch', 'ram']], 'n': [['pulch', 'rum']]},
             {'m': [['pulch', 'ri']], 'f': [['pulchra', 'e']], 'n': [['pulch', 'ri']]},
             {'m': [['pulchr', 'o']], 'f': [['pulchra', 'e']], 'n': [['pulchr', 'o']]},
             {'m': [['pulchr', 'o']], 'f': [['pulchra', '']], 'n': [['pulchr', 'o']]},
             {'m': [['pulch', 'ri']], 'f': [['pulchr', 'ae']], 'n': [['pulch', 'ra']]},
             {'m': [['pulch', 'ri']], 'f': [['pulchr', 'ae']], 'n': [['pulch', 'ra']]},
             {'m': [['pulchr', 'os']], 'f': [['pulchr', 'as']], 'n': [['pulch', 'ra']]},
             {'m': [['pulchr', 'orum']], 'f': [['pulchra', 'rum']], 'n': [['pulchr', 'orum']]},
             {'m': [['pulchr', 'is']], 'f': [['pulchr', 'is']], 'n': [['pulchr', 'is']]},
             {'m': [['pulchr', 'is']], 'f': [['pulchr', 'is']], 'n': [['pulchr', 'is']]}],
 'doctior': [{'m': [['docti', 'or']], 'f': [['docti', 'or']], 'n': [['doct', 'ius']]},
             {'m': [['docti', 'or']], 'f': [['docti', 'or']], 'n': [['doct', 'ius']]},
             {'m': [['docti', 'orem']], 'f': [['docti', 'orem']], 'n': [['doct', 'ius']]},
             {'m': [['docti', 'oris']], 'f': [['docti', 'oris']], 'n': [['docti', 'oris']]},
             {'m': [['docti', 'ori']], 'f': [['docti', 'ori']], 'n': [['docti', 'ori']]},
             {'m': [['docti', 'ore']], 'f': [['docti', 'ore']], 'n': [['docti', 'ore']]},
             {'m': [['docti', 'ores']], 'f': [['docti', 'ores']], 'n': [['docti', 'ora']]},
             {'m': [['docti', 'ores']], 'f': [['docti', 'ores']], 'n': [['docti', 'ora']]},
             {'m': [['docti', 'ores']], 'f': [['docti', 'ores']], 'n': [['docti', 'ora']]},
             {'m': [['docti', 'orum']], 'f': [['docti', 'orum']], 'n': [['docti', 'orum']]},
             {'m': [['docti', 'oribus']], 'f': [['docti', 'oribus']], 'n': [['docti', 'oribus']]},
             {'m': [['docti', 'oribus']], 'f': [['docti', 'oribus']], 'n': [['docti', 'oribus']]}],
 'hic': [{'m': [['hic', '']], 'f': [['haec', '']], 'n': [['hoc', '']]},
         {'m': None, 'f': None, 'n': None},
         {'m': [['hunc', '']], 'f': [['hanc', '']], 'n': [['hoc', '']]},
         {'m': [['huius', '']], 'f': [['huius', '']], 'n': [['huius', '']]},
         {'m': [['huic', '']], 'f': [['huic', '']], 'n': [['huic', '']]},
         {'m': [['hoc', '']], 'f': [['hac', '']], 'n': [['hoc', '']]},
         {'m': [['hi', '']], 'f': [['hae', '']], 'n': [['haec', '']]},
         {'m': None, 'f': None, 'n': None},
         {'m': [['hos', '']], 'f': [['has', '']], 'n': [['haec', '']]},
         {'m': [['horum', '']], 'f': [['harum', '']], 'n': [['horum', '']]},
         {'m': [['his', '']], 'f': [['his', '']], 'n': [['his', '']]},
         {'m': [['his', '']], 'f': [['his', '']], 'n': [['his', '']]}],
 'iste': [{'m': [['ist', 'e']], 'f': [['ist', 'a']], 'n': [['ist', 'ud']]},
          {'m': None, 'f': None, 'n': None},
          {'m': [['ist', 'um']], 'f': [['ist', 'am']], 'n': [['ist', 'ud']]},
          {'m': [['istius', '']], 'f': [['istius', '']], 'n': [['istius', '']]},
          {'m': [['isti', '']], 'f': [['isti', '']], 'n': [['isti', '']]},
          {'m': [['ist', 'o']], 'f': [['ist', 'a']], 'n': [['ist', 'o']]},
          {'m': [['isti', '']], 'f': [['istae', '']], 'n': [['ista', '']]},
          {'m': None, 'f': None, 'n': None},
          {'m': [['istos', '']], 'f': [['istas', '']], 'n': [['ista', '']]},
          {'m': [['istorum', '']], 'f': [['istarum', '']], 'n': [['istorum', '']]},
          {'m': [['istis', '']], 'f': [['istis', '']], 'n': [['istis', '']]},
          {'m': [['istis', '']], 'f': [['istis', '']], 'n': [['istis', '']]}],
 'is': [{'m': [['is', '']], 'f': [['ea', '']], 'n': [['id', '']]},
        {'m': None, 'f': None, 'n': None},
        {'m': [['eum', '']], 'f': [['eam', '']], 'n': [['id', '']]},
        {'m': [['eius', '']], 'f': [['eius', '']], 'n': [['eius', '']]},
        {'m': [['ei', '']], 'f': [['ei', '']], 'n': [['ei', '']]},
        {'m': [['eo', '']], 'f': [['ea', '']], 'n': [['eo', '']]},
        {'m': [['ei', ''], ['ii', '']], 'f': [['eae', '']], 'n': [['ea', '']]},
        {'m': None, 'f': None, 'n': None},
        {'m': [['eos', '']], 'f': [['eas', '']], 'n': [['ea', '']]},
        {'m': [['eorum', '']], 'f': [['earum', '']], 'n': [['eorum', '']]},
        {'m': [['eis', ''], ['iis', '']], 'f': [('eis', ''), ('iis', '')], 'n': [('eis', ''), ('iis', '')]},
        {'m': [['eis', ''], ['iis', '']], 'f': [('eis', ''), ('iis', '')], 'n': [('eis', ''), ('iis', '')]}],
 'qui': [{'m': [['qui', '']], 'f': [['quae', '']], 'n': [['quod', '']]},
         {'m': None, 'f': None, 'n': None},
         {'m': [['quem', '']], 'f': [['quam', '']], 'n': [['quod', '']]},
         {'m': [['cuius', '']], 'f': [['cuius', '']], 'n': [['cuius', '']]},
         {'m': [['cui', '']], 'f': [['cui', '']], 'n': [['cui', '']]},
         {'m': [['quo', '']], 'f': [['qua', '']], 'n': [['quo', '']]},
         {'m': [['qui', '']], 'f': [['quae', '']], 'n': [['quae', '']]},
         {'m': None, 'f': None, 'n': None},
         {'m': [['quos', '']], 'f': [['quas', '']], 'n': [['quae', '']]},
         {'m': [['quorum', '']], 'f': [['quarum', '']], 'n': [['quorum', '']]},
         {'m': [['quibus', '']], 'f': [['quibus', '']], 'n': [['quibus', '']]},
         {'m': [['quibus', '']], 'f': [['quibus', '']], 'n': [['quibus', '']]}],
 'quis': [{'m': [['quis', '']], 'f': [['quae', '']], 'n': [['quid', '']]},
          {'m': None, 'f': None, 'n': None},
          {'m': [['quem', '']], 'f': [['quam', '']], 'n': [['quid', '']]},
          {'m': [['cuius', '']], 'f': [['cuius', '']], 'n': [['cuius', '']]},
          {'m': [['cui', '']], 'f': [['cui', '']], 'n': [['cui', '']]},
          {'m': [['quo', '']], 'f': [['qua', '']], 'n': [['quo', '']]},
          {'m': [['qui', '']], 'f': [['quae', '']], 'n': [['quae', '']]},
          {'m': None, 'f': None, 'n': None},
          {'m': [['quos', '']], 'f': [['quas', '']], 'n': [['quae', '']]},
          {'m': [['quorum', '']], 'f': [['quarum', '']], 'n': [['quorum', '']]},
          {'m': [['quibus', '']], 'f': [['quibus', '']], 'n': [['quibus', '']]},
          {'m': [['quibus', '']], 'f': [['quibus', '']], 'n': [['quibus', '']]}],
 'idem': [{'m': [['idem', '']], 'f': [['eadem', '']], 'n': [['idem', '']]},
          {'m': None, 'f': None, 'n': None},
          {'m': [['eundem', '']], 'f': [['eandem', '']], 'n': [['idem', '']]},
          {'m': [['eius', 'dem']], 'f': [['eius', 'dem']], 'n': [['eius', 'dem']]},
          {'m': [['ei', 'dem']], 'f': [['ei', 'dem']], 'n': [['ei', 'dem']]},
          {'m': [['eo', 'dem']], 'f': [['ea', 'dem']], 'n': [['eo', 'dem']]},
          {'m': [['ei', 'dem'], ['ii', 'dem']], 'f': [['ea', 'edem']], 'n': [['ea', 'dem']]},
          {'m': None, 'f': None, 'n': None},
          {'m': [['eos', 'dem']], 'f': [['eas', 'dem']], 'n': [['ea', 'dem']]},
          {'m': [['eor', 'umdem']], 'f': [['ea', 'rumdem']], 'n': [['eor', 'umdem']]},
          {'m': [['eis', 'dem'], ['iis', 'dem']], 'f': [['eis', 'dem'], ['iis', 'dem']], 'n': [['eis', 'dem'], ['iis', 'dem']]},
          {'m': [['eis', 'dem'], ['iis', 'dem']], 'f': [['eis', 'dem'], ['iis', 'dem']], 'n': [['eis', 'dem'], ['iis', 'dem']]}]}

# ----------------------------------------------------------------- géométrie
LBL = ("N", "V", "AC", "G", "D", "AB", "Loc")
BASELINE_OFF = 5.75  # ligne de base reponse = haut du label de cas + 5.75
COLS_C_L = (91.2, 195.2)  # compact gauche : sg, pl
COLS_C_R = (333.2, 447.2)  # compact droite : sg, pl
COLS_S = (91.2, 233.2, 375.2)  # empile : m, f, n
HEAD_OFF = 1.09  # decalage vertical glose/info sous la ligne de titre


def put(page, x, y, text, size, kind, color):
    fontfile, fontname = {
        "r": (TTF_R, "LiberationSerif"),
        "b": (TTF_B, "LiberationSerif-Bold"),
        "i": (TTF_I, "LiberationSerif-Italic"),
    }[kind]
    page.insert_text((x, y), text, fontsize=size, fontname=fontname,
                     fontfile=fontfile, color=color)


def draw_cell(page, x, ybase, cell):
    if not cell:
        return
    x = float(x)
    for i, (rad, term) in enumerate(cell):
        if i:
            put(page, x, ybase, ", ", 10, "r", RED)
            x += F_REG.text_length(", ", 10)
        if rad:
            put(page, x, ybase, rad, 10, "b", RED)
            x += F_BOLD.text_length(rad, 10)
        if term:
            put(page, x, ybase, term, 10, "r", RED)
            x += F_REG.text_length(term, 10)


def labels_of_page(page):
    return [(w[0], w[1], w[4]) for w in page.get_text("words")
            if w[4] in LBL and w[0] < 400]


def table_rows(labels, x_title, y_title, kind):
    """Labels de cas du tableau, tries (y, texte), dans la fenetre sous son titre."""
    hmax = 190 if kind == "c" else 345
    if kind == "c":
        lo, hi = (45, 85) if x_title < 200 else (290, 320)
    else:
        lo, hi = (55, 90)
    rows = [(y, t) for (x, y, t) in labels
            if lo <= x <= hi and y_title - 5 < y <= y_title + hmax]
    rows.sort()
    return [y for (y, _) in rows], [t for (_, t) in rows]


def fill(doc):
    labels = {pno: labels_of_page(doc[pno]) for pno in range(doc.page_count)}
    # Les en-tetes, titres de tableaux et labels de cas sont DEJA dans le PDF
    # vierge (bachottage_clean.pdf) ; le remplissage n'ajoute que glose,
    # info grammaticale et reponses.
    for (pno, x, y, title, kind, key) in TABLES:
        page = doc[pno]
        gloss, info = GLOSS[key]
        gx = x + F_BOLD.text_length(title, 12) + 4.0
        put(page, gx, y + HEAD_OFF, gloss, 8.5, "i", DARK)
        ix = gx + F_ITA.text_length(gloss, 8.5) + 8.0
        put(page, ix, y + HEAD_OFF, info, 8.5, "r", GREY)

        ys, names = table_rows(labels[pno], x, y, kind)
        if kind == "c":
            cols = COLS_C_L if x < 200 else COLS_C_R
            data = NOUNS[key]
            assert names[:6] == ["N", "V", "AC", "G", "D", "AB"], (title, names)
            for i, row in enumerate(data):
                ybase = ys[i] + BASELINE_OFF
                draw_cell(page, cols[0], ybase, row["sg"])
                draw_cell(page, cols[1], ybase, row["pl"])
            if key == "domus":
                assert names[6] == "Loc", names
                # la ligne Loc se dessine 1,2 pt plus haut (alignee sur la ligne
                # pointillee, comme dans le PDF officiel)
                draw_cell(page, cols[0], ys[6] + BASELINE_OFF - 1.2, DOMUS_LOC)
        else:
            data = ADJS[key]
            assert len(data) == 12 and len(ys) == 12, (title, len(ys))
            for i, row in enumerate(data):
                ybase = ys[i] + BASELINE_OFF
                for g, col in zip(("m", "f", "n"), COLS_S):
                    draw_cell(page, col, ybase, row[g])


def check(candidate, official, tol=0.25):
    """Compare mot a mot avec tolerance de positionnement (bruit de metrics < 0,1 pt)."""
    a, b = fitz.open(candidate), fitz.open(official)
    if a.page_count != b.page_count:
        print(f"ECHEC : nombre de pages {a.page_count} != {b.page_count}")
        return False
    ok = True
    for pno in range(a.page_count):
        wa = [(w[0], w[1], w[4]) for w in a[pno].get_text("words")]
        wb = [(w[0], w[1], w[4]) for w in b[pno].get_text("words")]
        pool = list(wb)
        only_a = []
        for (x, y, t) in wa:
            best, bi = None, -1
            for i, (bx, by, bt) in enumerate(pool):
                if bt == t and abs(bx - x) <= tol and abs(by - y) <= tol:
                    d = abs(bx - x) + abs(by - y)
                    if best is None or d < best:
                        best, bi = d, i
            if bi < 0:
                only_a.append((round(x, 1), round(y, 1), t))
            else:
                pool.pop(bi)
        only_b = [(round(x, 1), round(y, 1), t) for (x, y, t) in pool]
        if only_a or only_b:
            ok = False
            print(f"page {pno + 1} : genéré seul = {only_a[:8]} ; officiel seul = {only_b[:8]}")
    print("CONTROLE : identique à l'officiel (mot à mot, ±%s pt)" % tol if ok
          else "CONTROLE : differences ci-dessus")
    a.close(); b.close()
    return ok


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", default=OUT_DEFAULT)
    ap.add_argument("--base", default=CLEAN)
    ap.add_argument("--check", action="store_true",
                    help="comparer au PDF officiel apres generation")
    args = ap.parse_args()

    doc = fitz.open(args.base)
    fill(doc)
    doc.save(args.out, garbage=3, deflate=True)
    doc.close()
    size_kb = os.path.getsize(args.out) / 1024
    print(f"ECRIT {args.out} ({size_kb:.0f} Ko)")
    if args.check:
        sys.exit(0 if check(args.out, OUT_DEFAULT) else 1)


if __name__ == "__main__":
    import sys
    main()
