# lapo — documents & applications pour le latin (9ᵉ/10ᵉ) et les maths

Fiches d'exercices PDF (générées par des scripts Python) et applications web
autonomes (un seul fichier HTML, données embarquées, fonctionnent hors-ligne).

## Applications web

| App | URL |
|---|---|
| Vocabulaire latin (Forum 9ᵉ/10ᵉ, QCM latin → français) | <https://adrbaragt.github.io/lapo/> |
| Conjugaisons des verbes (AMARE, LEGERE, DELERE, AUDIRE, CAPERE — formes latines à équivalents multiples) | <https://adrbaragt.github.io/lapo/latin/repetitionsverbes/app/> |

Les réglages et la progression de chaque app sont stockés dans le
`localStorage` de l'élève (aucun serveur, aucune donnée envoyée).

## Régénérer les applications

```bash
python3 latin/voc/build_vocab_app.py                      # app vocabulaire
python3 latin/repetitionsverbes/build_verbe_app.py        # app conjugaisons
```

`build_verbe_app.py` importe les données des scripts `gen_<verbe>.py`
voisins (source unique de vérité avec les fiches PDF).

## Fiches PDF

- `latin/repetitionsverbes/<VERBE>/` — fiches de conjugaison par verbe
  (`gen_<verbe>.py`, `gen_tableau_<verbe>.py`, docs `.md` associés)
- `latin/repetitionsverbes/TOUS/` — fiches mélangeant les 5 verbes
- `latin/repetitionsomnis/`, `latin/bachottage/` — fiches noms/adjectifs
- `latin/voc/` — dictionnaires JSON extraits du manuel Forum
- `maths/` — tests de maths (scans, LaTeX, PDF nettoyés)
