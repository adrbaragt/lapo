# Fiches de révision — déclinaisons des NOMS

Ce répertoire contient les fiches de révision de déclinaison **des noms
seulement**, générées par `gen_bachottage_noms.py`, dans le même esprit que
`repetitionsomnis/`, `repetitionsverbes/` et que `bachottage/gen_bachottage.py`
(version tous lemmes).

Différence clé avec la version tous-lemmes du répertoire `bachottage/` :
**pas de genre** dans les questions ni dans les corrections — on ne décline
que les 14 noms du corpus.

## Contenu d'une fiche

Chaque fiche = **2 pages A4** :

- **Page 1 — questions** : 2 colonnes de 15 questions (30 au total), réparties
  sur toute la hauteur de la page (aéré), chaque question suivie d'une ligne
  horizontale grise vierge.
- **Page 2 — corrections** : tableau de 30 lignes (15 + 15, colonne espaceuse
  au centre), sur une seule page (réduction automatique de la police si
  débordement).

## Les deux types

### Type « direct » (`direct_noms_N.pdf`)

On donne : **nom (lemme) + cas + nombre**. L'étudiant écrit la forme latine.

> *rosa* — accusatif, singulier → **rosam**
> *dies* — génitif, pluriel → **dierum**
> *manus* — vocatif, singulier → **manum, manus** (toutes les variantes)

### Type « inverse » (`reverse_noms_N.pdf`)

On donne une **forme** (ex. *civibus*). L'étudiant donne : **le mot (lemme),
le cas et le nombre** — toutes les possibilités quand la forme est ambiguë.

> *rosam* → rosa — accusatif, singulier
> *civis* → civis — nom. sg. / voc. sg. / gén. sg.
> *domus* → domus — nom. sg. / voc. sg. / acc. pl. / nom. pl. (etc.)

Correction : abréviations `nom./voc./acc./gén./dat./abl.` = cas, `sg./pl.` =
nombre (légende en tête de la page de correction).

## Corpus

14 noms : rosa, puer, manus, mare, vir, dies, corpus, urbs, domus, vis,
templum, civis, consul, ager.

Conventions (identiques au bachottage) : **pas de macrons**, toutes les
variantes incluses quand une forme en admet plusieurs (*domus* a de
nombreuses variantes 4ᵉ/2ᵉ déclinaison, *vis* radical *vi-*, *consul* gén. pl.
*consuluum/consulum*, etc.).

Pools :
- direct : 14 noms × 6 cas × 2 nombres = **168 combinaisons**.
- inverse : ~90 formes de noms distinctes (tirage aléatoire parmi elles).

## Utilisation

```
cd /home/hermes/nasdcsr/CTR/CI/DCSR/abarenco/default/D2c/hermes/lapo/latin/bachottage/repetitionsnoms
python3 gen_bachottage_noms.py --all          # direct + reverse, séries 1 à 5
python3 gen_bachottage_noms.py --direct       # direct seulement (1-5)
python3 gen_bachottage_noms.py --reverse 1 2  # inverse, séries 1 et 2
python3 gen_bachottage_noms.py --all 1        # les deux, série 1
```

Sorties : `direct_noms_1.pdf` … `direct_noms_5.pdf` et
`reverse_noms_1.pdf` … `reverse_noms_5.pdf`.

Les questions sont tirées avec un **seed déterministe** par série
(`Random(n * 42 + 7)` direct, `Random(n * 99 + 13)` inverse) : relancer sur
la même série reproduit la même fiche.

## Architecture

Identique à `gen_bachottage.py` :
- **Page 1** : `reportlab` Canvas, `y = q_top - q_h * (i + 0.5)` pour i=0..14
  (origine PDF en bas-gauche), 15 questions par colonne sur toute la hauteur.
- **Page 2** : `reportlab` platypus, un seul tableau de 16 lignes
  (`repeatRows=1`) en 7 colonnes + colonne espaceuse ; police réduite
  (×0.85, ×0.7) si le tableau déborde sur 2 pages.
- **Fusion** : `pypdf` assemble les 2 pages, assertions de contrôle.
- **Données** : dictionnaire `NOUNS` incrusté (tuples `(radical, terminaison)`),
  `cell_forms()` concatène, retire les macrons, déduplique.

## Vérifications effectuées

- 30/30 questions de la page 1 retrouvées + 30/30 corrections en page 2
  (contrôle automatique recalculé depuis le seed).
- Zéro mot de genre (masculin/féminin/neutre/masc./fém./neut.) dans les
  questions et les corrections — confirmées par scan du texte des 4 pages.
- Audit des formes : nominatif singulier = lemme pour les 14 noms.
- Inspection visuelle : titres « … — noms », 2 colonnes aérées, pas de
  débordement, tableau de correction sur une page.
