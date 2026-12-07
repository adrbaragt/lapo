# Comment regénérer les fiches d'exercice TOUS (verbes mélangés)

Ce répertoire contient le script `gen_tous.py` qui génère des fiches
d'exercice **mélangeant les formes des 5 verbes** des répertoires voisins :
**AMARE, LEGERE, DELERE, AUDIRE, CAPERE** (actif ET passif).

## Sorties

- **`reverse_TOUS_TF_1.pdf` à `reverse_TOUS_TF_5.pdf`** : fiches inverses
  « toutes formes », même mécanique que la série `reverse_<VERBE>_TF` des
  répertoires de verbes — l'élève voit une forme latine et doit donner
  **le verbe**, le mode, le temps, la voix, la personne et la traduction.
  **30 questions par fiche : 10 actives, 20 passives**, tirées parmi
  TOUTES les formes (indicatif, subjonctif, infinitif, impératif,
  participe, supin) des 4 verbes, mélangeées. Correction exhaustive sur
  page séparée (2 colonnes × 15, toutes les analyses possibles des formes
  ambiguës, avec le verbe et la traduction française).

Garanties par fiche : chaque verbe est représenté avec **au moins un
infinitif passif** (présent ou parfait) et **un impératif passif**, plus un
**infinitif OU un impératif actif** (au hasard par verbe, au moins 2 verbes
de chaque catégorie sur la fiche) ; les autres formes sont tirées au hasard.
Les doublets de 2e sg du passif (« x / y ») n'affichent qu'une variante,
sans collision avec les autres formes de la fiche (y compris entre verbes).

## Lancement (environnement propre obligatoire)

```bash
cd TOUS
env -i PATH=/usr/bin:/bin HOME=$HOME LANG=C.UTF-8 \
  /home/hermes/.hermes/hermes-agent/venv/bin/python3 gen_tous.py
# ou un sous-ensemble : ... gen_tous.py TF_1 TF_3
```

⚠️ `env -i` (PATH, HOME, LANG) obligatoire : sinon un PIL cassé hérité d'un
autre environnement fait échouer reportlab (`ImportError: cannot import name
'_imaging' from 'PIL'`).

## Source des données

`gen_tous.py` n'est **pas autonome** : il importe à l'exécution les modules
`gen_legere.py`, `gen_delere.py`, `gen_audire.py` et `gen_capere.py` des
répertoires voisins (formes latines, traductions françaises, table
`_AMBIG` des homographies). C'est la source unique de vérité : toute
correction faite dans un script verbe est automatiquement reflétée dans
les fiches TOUS au prochain tirage.

## Vérification rapide

```python
from pypdf import PdfReader
import re
for n in range(1, 6):
    t = PdfReader(f"reverse_TOUS_TF_{n}.pdf")
    assert len(t.pages) == 3                       # 2 pages questions + correction
    full = re.sub(r"\s+", " ", " ".join(p.extract_text() for p in t.pages))
    for v in ["AMARE", "LEGERE", "DELERE", "AUDIRE", "CAPERE"]:
        assert f"{v} —" in full                    # correction étiquetée par verbe
    assert full.count("Verbe:") == 30              # champ « Verbe » sur chaque question
    assert "■" not in full and not re.search(r"[āēīōū]", full)
```

## Pièges

- **Pas de macrons** dans les PDF (polices de base reportlab → carrés
  noirs) : tout est écrit sans macrons, y compris les formes importées.
- Homographies **entre verbes** : si une même surface appartient à deux
  verbes, la correction affiche les analyses des deux (aucun cas connu à
  ce jour parmi les 4 verbes, mais le mécanisme est là).
- Marge latérale réduite à 1,5 cm pour la page de correction (tableau à
  5 colonnes × 2, 18 cm utiles).
