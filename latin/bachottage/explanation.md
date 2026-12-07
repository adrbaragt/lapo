# Fiches de révision — déclinaisons (noms, adjectifs, pronoms)

Ce répertoire contient les fiches de révision de déclinaison, générées par
`gen_bachottage.py`, dans le même esprit que les fiches de `repetitionsomnis/`
et de `repetitionsverbes/`.

## Contenu d'une fiche

Chaque fiche = **2 pages A4** :

- **Page 1 — questions** : 2 colonnes de 15 questions (30 au total), réparties
  sur **toute la hauteur de la page** (aéré), chaque question suivie d'une
  ligne horizontale grise vierge pour écrire la réponse.
- **Page 2 — corrections** : tableau de 30 lignes (15 + 15 en deux moitiés,
  colonne espaceuse au centre), toutes sur une seule page (réduction
  automatique de la police si le tableau déborde).

## Les deux types de fiches

### Type « direct » (`direct_bachottage_N.pdf`)

On donne : **lemme + cas + nombre** (+ genre pour les adjectifs/pronoms).
L'étudiant écrit la forme latine.

> *rosa* — ablatif, singulier → **rosa**
> *doctior* — génitif, singulier, masculin → **doctioris**
> *vis* — vocatif, pluriel → **vies, vis** (toutes les variantes)

### Type « inverse » (`reverse_bachottage_N.pdf`)

On donne une **forme** (ex. *rosam*). L'étudiant donne : **le mot (lemme),
le cas, le nombre et le genre** — **toutes les possibilités** quand la forme
est ambiguë.

> *rosam* → rosa — accusatif, singulier
> *manus* → manus — nom. sg. / voc. sg. / acc. sg. / gén. sg. + nom. pl. / voc. pl. / acc. pl.
> *vetus* → vetus — nom. sg. masc. / nom. sg. fém. / nom. sg. neut. / voc. sg. … / acc. sg. neut.

La correction de l'inverse utilise des abréviations :
`masc./fém./neut.` = genre, `nom./voc./acc./gén./dat./abl.` = cas,
`sg./pl.` = nombre (légende en tête de la page de correction).

## Corpus de déclinaisons

26 lemmes, issus du bachottage (mêmes conventions que `bachottage_rempli_v2/v3.pdf` :
**pas de macrons**, toutes les variantes incluses quand une forme en admet
plusieurs) :

- **14 noms** : rosa, puer, manus, mare, vir, dies, corpus, urbs, domus,
  vis, templum, civis, consul, ager
- **12 adjectifs/pronoms** : bonus, fortis, acer, vetus, pulcher, doctior,
  hic, iste, is, qui, quis, idem

Pools de questions :
- direct : 14 noms × 6 cas × 2 nombres = 168 combinaisons +
  12 adjectifs × 6 cas × 2 nombres × 3 genres = 432 → 600 au total.
- inverse : ~220 formes distinctes (les formes identiques de noms et
  d'adjectifs sont distinguées dans les réponses : *manus* peut être le
  nom « main » ou… en pratique ici uniquement le nom, les formes
  d'adjectif apparaissent comme telles).

## Utilisation du script

```
cd /home/hermes/nasdcsr/CTR/CI/DCSR/abarenco/default/D2c/hermes/lapo/latin/bachottage
python3 gen_bachottage.py --all          # direct + reverse, séries 1 à 5
python3 gen_bachottage.py --direct       # direct seulement (1-5)
python3 gen_bachottage.py --reverse 1 2  # inverse, séries 1 et 2
python3 gen_bachottage.py --all 1        # les deux, série 1 uniquement
```

- `direct_bachottage_1.pdf` … `direct_bachottage_5.pdf`
- `reverse_bachottage_1.pdf` … `reverse_bachottage_5.pdf`

Les questions d'une série sont tirées aléatoirement avec un **seed
deterministe** (`Random(n * 42 + 7)` en direct, `Random(n * 99 + 13)` en
inverse) : relancer le script sur la même série reproduit exactement la
même fiche ; une série différente donne des questions différentes.
En inverse, la moitié des questions sont des formes de noms, l'autre
moitié des formes d'adjectifs/pronoms, toutes distinctes.

## Architecture technique (récapitulatif)

- **Page 1** : `reportlab` Canvas (contrôle exact des coordonnées Y ;
  origine PDF en bas-gauche, `y = q_top - q_h * (i + 0.5)` pour i = 0..14,
  les 15 questions occupent donc toute la hauteur entre les marges).
- **Page 2** : `reportlab` platypus, **un seul tableau** de 16 lignes
  (en-tête + 15, `repeatRows=1`) en 7 colonnes avec une colonne
  espaceuse de 0,3 cm au centre (sinon la grille des deux moitiés ne
  s'aligne pas). Si le tableau fait 2 pages, la police est réduite
  (×0.85 puis ×0.7).
- **Fusion** : `pypdf` assemble les deux pages dans le PDF final, puis
  assertions de contrôle (2 pages, texte « Correction » présent).
- **Les données de déclinaison** (dictionnaires `NOUNS`/`ADJS`) sont
  incrustées dans le script (extraites de `fill_v4.py`), avec la même
  convention de tuples `(radical, terminaison)` ; `cell_forms()`
  concatène, retire les macrons et **déduplique** les variantes.
  Corrigées par rapport aux données initiales du bachottage :
  *idem* abl. pl. = *eisdem* partout (la coquille « eisdemdem » du
  bachottage rempli n'est pas propagée).

## Vérifications effectuées

- 30/30 questions de page 1 retrouvées dans le texte du PDF, 30/30
  corrections correspondantes présentes en page 2 (contrôle automatique
  recalcul depuis le seed).
- Audit linguistique des 222 formes de noms + formes d'adjectifs :
  nominatif singulier = lemme pour les 14 noms, aucune coquille de
  concaténation.
- Inspection visuelle des 4 pages (2 colonnes aérées, pas de débordement,
  tableau de correction sur une page).

## `fill_v8.py` — régénération du bachottage rempli (v7)

Convention de noms historique : `fill_vN.py` produit `bachottage_rempli_v(N-1).pdf`
(donc `fill_v8.py` → `bachottage_rempli_v7.pdf`). Le PDF vierge
`bachottage_clean.pdf` contient déjà les en-têtes de page, les titres
« N) lemma » et les labels de cas (N V AC G D AB, + Loc pour *domus*) ;
le script n'ajoute que, pour chaque tableau, la glose française (italique
8,5 pt `#1A1A1A`, à largeur de titre + 4 pt), l'info « nᵉ décl. — genre »
(8,5 pt `#404040`, + 8 pt) et les réponses en rouge `#B80000`
(Liberation Serif 10 pt, radical en gras + terminaison en romain,
variantes séparées par « , »).

Géométrie recalibrée sur le PDF officiel : ligne de base d'une réponse =
haut du label de cas + 5,75 pt ; colonnes compact 91,2/195,2 (gauche) et
333,2/447,2 (droite), empilées 91,2/233,2/375,2 ; la ligne Loc
(*domi*) se dessine 1,2 pt plus haut.

L'itération v8 = données v7 (pluriel de *vis* restauré) + corrections du
31 octobre 2026 : vocatif supprimé des pronoms (*hic, iste, is, qui,
quis, idem* — les pronoms latins n'ont pas de vocatif, les adjectifs
comme *doctior* le conservent), génitif pluriel de *domus* « domuum,
domorum », datif/ablatif pluriels d'*is/ea/id* « eis, iis » aux trois
genres (nominatif pluriel masculin « ei, ii »).

Usage : `python3 fill_v8.py` (écrit `bachottage_rempli_v7.pdf` à côté du
script), `--out` pour une autre destination, `--check` pour comparer au
PDF officiel mot à mot (tolérance ±0,25 pt). Le script a été
reconstruit le 31 octobre 2026 après la purge du scratch Hermes qui
contenait l'original ; **il remplace l'édition manuelle du PDF** :
modifier les dictionnaires `NOUNS`/`ADJS`/`TABLES`/`GLOSS` en tête de
script, relancer, contrôler avec `--check`.

Versionnement : les trois corrections ayant été appliquées à chaud sur
le v7, la release officielle **`bachottage_rempli_v8.pdf`** (1ᵉʳ nov.) a
été produite par `python3 fill_v8.py --out bachottage_rempli_v8.pdf` —
contenu strictement identique au v7 corrigé (contrôle mot à mot
conforme), l'état pré-correction du v7 étant archivé dans
`olddocs/bachottage_rempli_v7_avant_correction_oct2026.pdf`.

**`fill_v9.py` → `bachottage_rempli_v9.pdf`** (1ᵉʳ nov.) : numérotation
désormais *alignée* (script vN = PDF vN, la convention v(N−1) des
originaux est abandonnée). Nouveautés v9, tableau *idem* (vérifiées
Wiktionnaire : *iīdem / iīsdem / eīsdem*) : nominatif pluriel masculin
« eidem, iidem » ; datif et ablatif pluriels « eisdem, iisdem » aux
trois genres — symétrie parfaite avec « ei, ii » et « eis, iis » du
tableau *is/ea/id*. Diff de contrôle vs v8 : uniquement les 5 lignes
concernées de la page 9, rien d'autre sur les 9 pages.
