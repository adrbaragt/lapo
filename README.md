# lapo — documents & applications pour le latin (9ᵉ/10ᵉ), l'anglais et les maths

Fiches d'exercices PDF (générées par des scripts Python) et applications web
autonomes (un seul fichier HTML, données embarquées, fonctionnent hors-ligne).

## Applications web

| App | URL |
|---|---|
| Vocabulaire latin (Forum 9ᵉ/10ᵉ + listes « Mots à retenir » 11.5 & 11.6 (classe 11.6 par défaut) — modes Mémoire (rappel actif : mot minimal → 5 s → fiche complète → auto-évaluation) et QCM latin → français) | <https://adrbaragt.github.io/lapo/> |
| Conjugaisons des verbes (10 verbes — AMARE, LEGERE, DELERE, AUDIRE, CAPERE + les déponents IMITARI, VERERI, UTI, BLANDIRI, PATI, avec un groupe « ⭐ Les 5 déponents » en plus de « Tous les verbes » — modes Mémoire (forme latine tirée au hasard → temps, personne et sens, rappel actif auto-évalué) et QCM (reconnaissance des formes latines à équivalents multiples)) | <https://adrbaragt.github.io/lapo/verbes/> |
| Vocabulaire anglais (Nathan, semaines 10-14, QCM au choix anglais → français, français → anglais ou mélangé) | <https://adrbaragt.github.io/lapo/english/voc/app/> |
| Verbes irréguliers anglais (140 verbes, QCM français → anglais, les 3 formes dans les 4 propositions, compte à rebours avant les réponses) | <https://adrbaragt.github.io/lapo/english/voc/app/verbes/> |

Les réglages et la progression de chaque app sont stockés dans le
`localStorage` de l'élève (aucun serveur, aucune donnée envoyée).

## Régénérer les applications

```bash
python3 latin/voc/build_vocab_app.py                      # app vocabulaire latin
python3 latin/repetitionsverbes/build_verbe_app.py        # app conjugaisons latines
python3 english/voc/build_vocab_app.py                    # app vocabulaire anglais (s. 10-14)
python3 english/voc/build_verbs_app.py                    # app verbes irréguliers anglais
```

`build_verbe_app.py` importe les données des scripts `gen_<verbe>.py`
voisins (source unique de vérité avec les fiches PDF).
Les apps anglais lisent les dictionnaires JSON de `english/voc/dictionary/`
(transcrits des fiches Nathan `english/voc/raw/`, ratures incluses).

## Fiches PDF

- `latin/repetitionsverbes/<VERBE>/` — fiches de conjugaison par verbe
  (`gen_<verbe>.py`, `gen_tableau_<verbe>.py`, docs `.md` associés)
- `latin/repetitionsverbes/IMITARI/`, `VERERI/`, `UTI/`, `BLANDIRI/`, `PATI/` —
  tableaux de conjugaison complets des déponents *imitor*, *vereor*, *utor*,
  *blandior* et du « mixte » *patior* (formes vérifiées sur le Wiktionnaire) ;
  le `gen_<inf>.py` de chaque dossier alimente l'app conjugaisons (les 5 verbes
  y figurent individuellement et en mélange via le groupe « Les 5 déponents »)
- `latin/repetitionsverbes/TOUS/` — fiches mélangeant les 5 verbes
- `latin/repetitionsomnis/`, `latin/bachottage/` — fiches noms/adjectifs
- `latin/voc/` — dictionnaires JSON extraits du manuel Forum
  (`dico_latin_11_5.json` / `dico_latin_11_6.json` : listes « Mots à retenir »
  transcrites des scans `voc11_5.pdf` / `voc11_6.pdf`)
- `english/voc/raw/` — fiches Nathan scannées (semaines 10-14) + liste verbes irréguliers
- `english/voc/dictionary/` — dictionnaires JSON (typologie, anglais, traduction française)
- `maths/` — tests de maths (scans, LaTeX, PDF nettoyés)
