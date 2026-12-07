# Regénération des lots de fiches de révision

Prompt à donner à l'agent pour reproduire l'ensemble du contenu de ce
répertoire (`…/lapo/latin/bachottage/lots_revisions/`).

## Instructions (à copier-coller)

> Génère 6 lots de fiches de révision latines dans le sous-répertoire
> `lots_revisions/` du dossier `bachottage/` (crée-le si besoin).
> Pour chaque lot : 10 fiches directes + 10 fiches inverses, séries 1 à 10.
>
> - **Lot1** — tous les noms : `gen_bachottage_noms.py --all 1..10` (15 noms)
> - **Lot2** — les 6 adjectifs : `gen_bachottage_adj.py --adjs bonus fortis acer vetus pulcher doctior`
> - **Lot3** — pronoms hic, iste, is : `gen_bachottage_adj.py --adjs hic iste is`
> - **Lot4** — pronoms qui, quis, idem : `gen_bachottage_adj.py --adjs qui quis idem`
> - **Lot5** — tous les pronoms/adjectifs (12 lemmes) : `gen_bachottage_adj.py` sans `--adjs`
> - **Lot6** — tous les éléments (noms + adjectifs + pronoms) : `gen_bachottage.py --all 1..10`
>
> Préfixes de fichiers par lot (option `--tag`) : `lot1`, `lot2`,
> `pronom1`, `pronom2`, `pronomtous` (aucun pour Lot6).
> Efface d'abord les fiches existantes du lot si régénération demandée.
>
> Puis crée les deux fichiers concaténés `direct_tout.pdf` et
> `reverse_tout.pdf` (les 60 fiches de chaque type, dans l'ordre
> lot1 → lot6, séries 1 → 10).

## Commandes exactes

```bash
BASE="…/lapo/latin/bachottage"
OUT="$BASE/lots_revisions"
SERIES="1 2 3 4 5 6 7 8 9 10"
mkdir -p "$OUT"

# Lot1 : tous les noms (15 lemmes, option --names non utilisée)
python3 "$BASE/repetitionsnoms/gen_bachottage_noms.py" --all $SERIES --out "$OUT" --tag lot1

# Lot2 : les 6 adjectifs
python3 "$BASE/gen_bachottage_adj.py" --all $SERIES --out "$OUT" --tag lot2 \
    --adjs bonus fortis acer vetus pulcher doctior

# Lot3 : pronoms hic, iste, is (tag pronom1)
python3 "$BASE/gen_bachottage_adj.py" --all $SERIES --out "$OUT" --tag pronom1 \
    --adjs hic iste is

# Lot4 : pronoms qui, quis, idem (tag pronom2)
python3 "$BASE/gen_bachottage_adj.py" --all $SERIES --out "$OUT" --tag pronom2 \
    --adjs qui quis idem

# Lot5 : tous les pronoms/adjectifs (12 lemmes, tag pronomtous)
python3 "$BASE/gen_bachottage_adj.py" --all $SERIES --out "$OUT" --tag pronomtous

# Lot6 : tous les éléments (noms + adjectifs + pronoms)
python3 "$BASE/gen_bachottage.py" --all $SERIES --out "$OUT"

# Concaténation globale (à faire APRÈS les 6 lots) :
#   direct_tout.pdf  = les 60 fiches directes (lot1..lot6, dans cet ordre)
#   reverse_tout.pdf = les 60 fiches inverses (même ordre)
python3 - <<'PY'
import os
from pypdf import PdfReader, PdfWriter
BASE = "…/lapo/latin/bachottage"
OUT = os.path.join(BASE, "lots_revisions")
SERIES = range(1, 11)
ORDER = [
    ("direct_noms_lot1", "reverse_noms_lot1"),
    ("direct_adj_lot2", "reverse_adj_lot2"),
    ("direct_adj_pronom1", "reverse_adj_pronom1"),
    ("direct_adj_pronom2", "reverse_adj_pronom2"),
    ("direct_adj_pronomtous", "reverse_adj_pronomtous"),
    ("direct_bachottage", "reverse_bachottage"),
]
for outname, kind in (("direct_tout.pdf", 0), ("reverse_tout.pdf", 1)):
    w = PdfWriter()
    for tag in (ORDER[i][kind] for i in range(len(ORDER))):
        for n in SERIES:
            r = PdfReader(os.path.join(OUT, f"{tag}_{n}.pdf"))
            for pg in r.pages:
                w.add_page(pg)
    w.write(os.path.join(OUT, outname))
    print(outname, "créé")
PY
```

Les deux fichiers concaténés font 120 pages chacun (60 fiches × 2 pages),
ordonnés lot1 → lot6, séries 1 → 10.

`--tag TAG` ajoute le préfixe `TAG_` au nom de fichier (ex. `--tag lot2`
→ `direct_adj_lot2_1.pdf`). L'option `--tag` n'existe que dans
`gen_bachottage_noms.py` et `gen_bachottage_adj.py` ; `gen_bachottage.py`
(Lot6) n'a pas de préfixe.

## Détail des lots

| Lot | Lemmes | Préfixe (`--tag`) | Fichiers |
|-----|--------|------------------|----------|
| lot1 | 15 noms : rosa, puer, manus, mare, vir, dies, corpus, urbs, domus, vis, templum, civis, consul, ager, dominus | `lot1` | `direct_noms_lot1_1..10`, `reverse_noms_lot1_1..10` |
| lot2 | 6 adjectifs : bonus, fortis, acer, vetus, pulcher, doctior | `lot2` | `direct_adj_lot2_1..10`, `reverse_adj_lot2_1..10` |
| lot3 | pronoms : hic, iste, is | `pronom1` | `direct_adj_pronom1_1..10`, `reverse_adj_pronom1_1..10` |
| lot4 | pronoms : qui, quis, idem | `pronom2` | `direct_adj_pronom2_1..10`, `reverse_adj_pronom2_1..10` |
| lot5 | 12 lemmes adjectifs+pronoms | `pronomtous` | `direct_adj_pronomtous_1..10`, `reverse_adj_pronomtous_1..10` |
| lot6 | les 26 lemmes (15 noms + 12 adj/pron) | *(aucun)* | `direct_bachottage_1..10`, `reverse_bachottage_1..10` |
| *(globale)* | concaténation des 6 lots | *(aucun)* | `direct_tout.pdf`, `reverse_tout.pdf` (120 pages chacun) |

## Conventions

- 1 fiche = 2 pages A4 : page 1 questions (30, en 2 colonnes de 15),
  page 2 tableau de correction.
- 30 questions par fiche, tirage déterministe (graine = numéro de série).
- Données de déclinaison = **v7** (source de vérité :
  `bachottage_rempli_v7.pdf`) : formes vérifiées sur ≥3 sources,
  sans macrons ; vis : pluriel présent (vires/virium/viribus),
  vocatif sg. et « vim » absents ; domus dat/abl. sg. = domui / domu ;
  civis acc. pl. = cives ; is : nom. pl. m. = ei, ii, dat./abl. pl. m. = eis, iis.
- Cellules sans forme (ex. vocatif de hic/haec/hoc) : exclues des
  questions (pas de question sans réponse).
- Sous-ensemble : option `--names` (noms) ou `--adjs` (adjectifs/pronoms) ;
  les fiches affichent le sous-ensemble dans la ligne d'instruction.
- Le script `gen_bachottage_adj.py` (dérivé de `gen_bachottage.py`) sert
  pour les lots 2-5 ; `gen_bachottage_noms.py` pour les noms seuls.

## Vérification

Après génération, contrôler que le répertoire contient bien 120 fichiers
(6 lots × 10 séries × 2 types) + les 2 concaténés `direct_tout.pdf` et
`reverse_tout.pdf` (122 PDFs au total), que chaque PDF a 2 pages dont la 2e
commence par « Correction », et que chaque concaténé fait 120 pages (60
fiches × 2).
