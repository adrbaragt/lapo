# Instructions: Generate fiches de revision pour omnis, omne

## Contexte

L'adjectif latin *omnis, omnis, omne* (tout, toute, tous, toutes) se declinait
en 8 formes distinctes:

- **omnis** — nominatif masc./fem. sing. ou genitif masc./fem./neut. sing.
- **omne** — nominatif/accusatif neut. sing.
- **omnem** — accusatif masc./fem. sing.
- **omni** — datif/ablatif masc./fem./neut. sing.
- **omnes** — nominatif/accusatif masc./fem. plur.
- **omnia** — nominatif/accusatif neut. plur.
- **omnium** — genitif masc./fem./neut. plur.
- **omnibus** — datif/ablatif masc./fem./neut. plur.

## Deux types d'exercice

### 1. Exercice direct (reconnaissance de formes)

On donne une forme de *omnis* (par exemple "omnibus"). L'etudiant doit
determiner **toutes** les combinaisons possibles de genre, cas et nombre
auxquelles cette forme correspond.

Exemple: "omnibus" = datif ou ablatif pluriel, masculin, feminin ou neutre
(6 possibilites au total).

### 2. Exercice inverse (trouver la forme)

On donne un genre (masc./fem./neut), un cas (nominatif, accusatif, genitif,
datif, ablatif) et un nombre (singulier/pluriel). L'etudiant doit ecrire la
forme correcte de *omnis*.

Exemple: "masculin, genitif, pluriel" = omnium

## Format des PDF

Chaque fiche est un PDF A4 de **2 pages**:

- **Page 1**: 30 questions disposees en 2 colonnes de 15 questions chacune.
  Les questions sont aerees pour occuper toute la hauteur de la page A4.
- **Page 2**: corrections sous forme de tableau compact en 2 colonnes.

### Exercice direct

- Questions 1-15 dans la colonne de gauche, 16-30 dans la colonne de droite.
- Chaque question presente une forme (en italique), suivie de 3 lignes pour
  ecrire les possibilites (Genre : ... Cas : ... Nombre : ...).
- La correction liste pour chaque question toutes les analyses possibles.

### Exercice inverse

- Questions 1-15 dans la colonne de gauche, 16-30 dans la colonne de droite.
- Chaque question presente une combinaison genre/cas/nombre (en italique),
  suivie d'une ligne "Forme : ..." a remplir.
- La correction donne la forme correspondante.

## Generation des fiches

Le script `gen_omnis.py` genere les fiches automatiquement.

### Prerequis

```bash
pip install reportlab pypdf
```

### Utilisation

```bash
# Generer les series 1-5 des deux types (par defaut)
python3 gen_omnis.py --all

# Generer uniquement les exercices directs, series 1-5
python3 gen_omnis.py --direct

# Generer uniquement les exercices inverses, series 1-5
python3 gen_omnis.py --reverse

# Generer des series specifiques
python3 gen_omnis.py --direct 6 7 8
python3 gen_omnis.py --all 1 10

# Aide
python3 gen_omnis.py --help
```

### Fichiers produits

- `direct_omnis_N.pdf` — exercice direct, serie N
- `reverse_omnis_N.pdf` — exercice inverse, serie N

### Variabilite entre series

- **Exercice direct**: les 30 questions sont tirees aleatoirement parmi les
  8 formes, avec un ponderation proportionnelle au nombre de possibilites
  (une forme avec 6 analyses comme "omnibus" apparait plus souvent qu'une
  forme avec 2 analyses comme "omne"). La graine aleatoire depend du numero
  de serie, donc la serie N produit toujours la meme sequence.

- **Exercice inverse**: les 30 combinaisons (genre x cas x nombre) sont
  melangees aleatoirement. Chaque serie presente une permutation differente
  des 30 combinaisons possibles.

## Generation a partir de zero (prompt pour Hermes)

Pour regenerer ces fiches en demarrant une nouvelle session avec Hermes,
voici le prompt a utiliser:

```
Dans le directory .../CTR/CI/DCSR/abarenco/default/D2c/hermes/lapo/latin/repetitionsomnis,
tu trouveras une fiche detailleant la declinaison de l'adjectif omnis, is, e en latin.
Je voudrais que tu me crees des fiches de revision A4.

Pour chaque fiche, 2 pages A4:
- Page 1: 30 questions en 2 colonnes (15 par colonne), aerees sur toute la hauteur
- Page 2: corrections en tableau compact 2 colonnes

Crée 2 types de fiches:

1. Direct (direct_omnis_1..5.pdf): on donne une forme de omnis (ex: omnibus),
   l'etudiant doit trouver toutes les combinaisons possibles (genre, cas, nombre).
   Ex: omnibus = datif ou ablatif pluriel, masculin/feminin/neutre.

2. Inverse (reverse_omnis_1..5.pdf): on donne genre + cas + nombre,
   l'etudiant doit trouver la forme correspondante.
   Ex: masculin, genitif, pluriel = omnium

Chaque serie (1-5) doit avoir un ordre different de questions.
Charge les skills educational-exercise-pdfs et latin-verb-drills pour le
pattern de generation PDF. Le script gen_omnis.py deja present dans le
directory devrait etre fonctionnel — utilise-le ou adapte-le.
```

## Notes techniques (pitfalls deja rencontres et corriges)

- **Page 1 en Canvas reportlab** (et non platypus) : une Table a 2 colonnes
  conteneurisee dans une Frame depasse la hauteur du cadre (LayoutError).
  Le Canvas dessine directement les questions avec des coordonnees Y
  calculées : `q_top = ph - top_margin - 34`, `q_h = (q_top - bottom_margin) / 15`,
  question i a `y = q_top - q_h * (i + 0.5)`. Attention : dans PDF l'origine
  est en bas-gauche (Y inverse) — une erreur de sens fait que toutes les
  questions s'empilent dans une bande au haut de la page.
- **Page 2 : UN SEUL tableau** (16 lignes dont l'en-tete, repeatRows=1)
  contenant les 30 corrections (1-15 a gauche, 16-30 a droite). Ne PAS
  faire 15 Tableaux separes : les grille ne s'alignent pas et seulement
  ~12 entrees tiennent. Le tableau a 7 colonnes
  [N°, Forme, Analyses, espaceur, N°, Forme, Analyses] — la cellule
  espaceur doit etre ajoutée a CHAQUE ligne ; sans elle le bloc droit est
  décalé d'une colonne et les formes s'empechent en fragments ("om" / "ne").
- **Largeur du tableau** : garder le total < largeur du cadre (ex.
  0.6+1.9+5.2+0.3+0.6+1.9+5.2 cm = 15.7 cm < 16.5 cm utilisables).
  Verifier les positions des lignes de grille avec pypdf get_drawings().
- **Legendes abbrevees** dans les corrections (masc./fém./neut.,
  nom./acc./gén./dat./abl., sg./pl.) avec une ligne de legende, pour que
  chaque analyse occupe une seule ligne.
- Les deux pages sont fusionnées avec pypdf (PdfReader/PdfWriter).
- Les accents sont gérés via des sequences unicode Python (\u00e9, etc.).
- Verification : render les pages en PNG (pymupdf get_pixmap) + inspection
  visuelle, et controle programmatique que la question N de la page 1
  correspond a la correction N de la page 2 (positions x/y des mots).
