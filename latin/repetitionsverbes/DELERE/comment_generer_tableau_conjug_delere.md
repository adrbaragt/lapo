# Comment générer le tableau de conjugaison complet DELERE

Le script `gen_tableau_delere.py` (même répertoire) génère **`conjugaison_delere_complet.pdf`** : le tableau de conjugaison complet du verbe **DELERE** (2e conjugaison, détruire, effacer) à l'**indicatif** (6 temps), au **subjonctif** (4 temps), à l'**infinitif**, à l'**impératif** et au **participe**, pour les **voix active et passive**. Script **autonome** (gabarit interne) avec une rubrique SUPIN ajoutée côté passif, pour l'ablatif.

## Résultat attendu

PDF A4 de **2 pages** :

- **Page 1 — voix ACTIVE** : INDICATIF (6 temps, parfait 3e pl. « deleverunt / delevere »), SUBJONCTIF (4 temps), IMPÉRATIF PRÉSENT (*dele* / *delete*), INFINITIF (présent *delere*, parfait *delevisse*, futur *deleturus, -a, -um esse*), PARTICIPE (présent *delens, delentis*, futur *deleturus, -a, -um*, parfait inexistant) et SUPIN (accusatif *deletum*).
- **Page 2 — voix PASSIVE** : les mêmes rubriques au passif (parfaits = périphrases *deletus, -a, -um* + sum/eram/ero/sim/essem, formes masculines affichées ; impératif *delere* / *delimini* ; infinitif *deleri* / *deletum esse* / *deletum iri* ; participe : présent inexistant, futur/gérondif *delendus, -a, -um*, parfait *deletus, -a, -um*), **plus la rubrique SUPIN (ablatif *deletu*)**, puis les notes de bas de page : accord des parfaits passifs, variantes de 2e sg (delere = deleris ; delebare = delebaris ; delebere = deleberis ; deleare = delearis ; delerere = delereris) — dans le tableau les DEUX variantes restent affichées — variante « longue » *delevere*, note propre au verbe, source.
- Aux rubriques INFINITIF et PARTICIPE, la **traduction française en italique** sous chaque forme latine. Dans les tableaux INDICATIF et SUBJONCTIF (actif et passif), la traduction française de la **forme en « je »** apparaît en italique sous le nom de chaque temps (ex. « je détruis » sous Présent, « je suis détruit(e) » au passif).
- Dans les tableaux conjugués : **lignes = personnes**, **colonnes = temps**.

## Étapes

1. **Prérequis** : `reportlab` et `pypdf` (venv Hermes).
2. **Exécuter** (répertoire de sortie optionnel, défaut = répertoire du script) :
   ```bash
   env -i PATH=/usr/bin:/bin HOME=$HOME LANG=C.UTF-8 \
     /home/hermes/.hermes/hermes-agent/venv/bin/python3 gen_tableau_delere.py [repertoire_sortie]
   ```
   ⚠️ Environnement propre (`env -i` avec {PATH, HOME, LANG}) obligatoire (PIL cassé sinon).
3. **Vérifier** avec pypdf :
   ```python
   from pypdf import PdfReader
   import re
   t = PdfReader("conjugaison_delere_complet.pdf")
   assert len(t.pages) == 2
   full = re.sub(r"\s+", " ", " ".join(p.extract_text() for p in t.pages))
   for probe in ["INDICATIF — voix active", "INDICATIF — voix passive",
                 "SUBJONCTIF — voix active", "SUBJONCTIF — voix passive",
                 "deleo", "deleor", "delerentur", "deletus sum",
                 "deleverunt / delevere", "je détruis",
                 "INFINITIF — voix active", "delevisse", "PARTICIPE — voix passive",
                 "delendus, -a, -um", "deletus, -a, -um", "SUPIN", "deletum", "deletu"]:
       assert probe in full, probe
   assert "■" not in full and not re.search(r"[āēīōū]", full)  # ni glyphes manquants ni macrons
    assert "Présent je détruis" in full          # forme en « je » sous l'en-tete du temps
    assert "Présent je suis détruit(e)" in full     # idem, voix passive
   ```

## Vérification des formes

Même validation que les fiches (16 nov. 2026, deux agents indépendants) : la validation a fait tomber le thème fantôme « delit- » : *delitus, delitum, deliturus* appartiennent à **delinō** (enduire), pas à *deleō*. Tout le système du supin a été mis sur « delet- » ; le subjonctif plus-que-parfait 3e pl. corrigé en **delevissent** (et non *delevisissent*).
Sources : Wiktionnaire EN https://en.wiktionary.org/wiki/deleo#Latin + Wiktionnaire FR https://fr.wiktionary.org/wiki/Conjugaison:latin/deleo , corroboré par Cactus2000 et Dicolatin.

## Pièges

- **Pas de macrons** (ā ē ī ō ū) dans le PDF : les polices de base de reportlab ne les rendent pas → carrés noirs. Tout est écrit sans macrons.
- **Marges** : 1,3 cm latérales pour faire tenir 7 colonnes.
- Cas des cellules longues : retour à la ligne dans la cellule — normal, normaliser les espaces avant comparaison.

## Scripts liés

- `gen_delere.py` : fiches d'exercices directes et inverses — voir `comment_generer_des_fiches_dexercices.md`.
