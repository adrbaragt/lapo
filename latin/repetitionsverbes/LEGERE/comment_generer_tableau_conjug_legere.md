# Comment générer le tableau de conjugaison complet LEGERE

Le script `gen_tableau_legere.py` (même répertoire) génère **`conjugaison_legere_complet.pdf`** : le tableau de conjugaison complet du verbe **LEGERE** (3e conjugaison, recueillir ; lire) à l'**indicatif** (6 temps), au **subjonctif** (4 temps), à l'**infinitif**, à l'**impératif** et au **participe**, pour les **voix active et passive**. Script **autonome** (gabarit interne) avec une rubrique SUPIN ajoutée côté passif, pour l'ablatif.

## Résultat attendu

PDF A4 de **2 pages** :

- **Page 1 — voix ACTIVE** : INDICATIF (6 temps, parfait 3e pl. « legerunt / legere »), SUBJONCTIF (4 temps), IMPÉRATIF PRÉSENT (*lege* / *legite*), INFINITIF (présent *legere*, parfait *legisse*, futur *lecturus, -a, -um esse*), PARTICIPE (présent *legens, legentis*, futur *lecturus, -a, -um*, parfait inexistant) et SUPIN (accusatif *lectum*).
- **Page 2 — voix PASSIVE** : les mêmes rubriques au passif (parfaits = périphrases *lectus, -a, -um* + sum/eram/ero/sim/essem, formes masculines affichées ; impératif *legere* / *legimini* ; infinitif *legi* / *lectum esse* / *lectum iri* ; participe : présent inexistant, futur/gérondif *legendus, -a, -um*, parfait *lectus, -a, -um*), **plus la rubrique SUPIN (ablatif *lectu*)**, puis les notes de bas de page : accord des parfaits passifs, variantes de 2e sg (legere = legeris ; legebare = legebaris ; legere = legeris ; legare = legaris ; legerere = legereris) — dans le tableau les DEUX variantes restent affichées — variante « longue » *legere*, note propre au verbe, source.
- Aux rubriques INFINITIF et PARTICIPE, la **traduction française en italique** sous chaque forme latine. Dans les tableaux INDICATIF et SUBJONCTIF (actif et passif), la traduction française de la **forme en « je »** apparaît en italique sous le nom de chaque temps (ex. « je lis » sous Présent, « je suis lu(e) » au passif).
- Dans les tableaux conjugués : **lignes = personnes**, **colonnes = temps**.

## Étapes

1. **Prérequis** : `reportlab` et `pypdf` (venv Hermes).
2. **Exécuter** (répertoire de sortie optionnel, défaut = répertoire du script) :
   ```bash
   env -i PATH=/usr/bin:/bin HOME=$HOME LANG=C.UTF-8 \
     /home/hermes/.hermes/hermes-agent/venv/bin/python3 gen_tableau_legere.py [repertoire_sortie]
   ```
   ⚠️ Environnement propre (`env -i` avec {PATH, HOME, LANG}) obligatoire (PIL cassé sinon).
3. **Vérifier** avec pypdf :
   ```python
   from pypdf import PdfReader
   import re
   t = PdfReader("conjugaison_legere_complet.pdf")
   assert len(t.pages) == 2
   full = re.sub(r"\s+", " ", " ".join(p.extract_text() for p in t.pages))
   for probe in ["INDICATIF — voix active", "INDICATIF — voix passive",
                 "SUBJONCTIF — voix active", "SUBJONCTIF — voix passive",
                 "lego", "legor", "legerentur", "lectus sum",
                 "legerunt / legere", "je lis",
                 "INFINITIF — voix active", "legisse", "PARTICIPE — voix passive",
                 "legendus, -a, -um", "lectus, -a, -um", "SUPIN", "lectum", "lectu"]:
       assert probe in full, probe
   assert "■" not in full and not re.search(r"[āēīōū]", full)  # ni glyphes manquants ni macrons
    assert "Présent je lis" in full          # forme en « je » sous l'en-tete du temps
    assert "Présent je suis lu(e)" in full     # idem, voix passive
   ```

## Vérification des formes

Même validation que les fiches (16 nov. 2026, deux agents indépendants) : deux corrections ont été apportées après validation : présent actif 2e pl. **legitis** (et non *legistis*, réservé au parfait) et variante passive 2e sg. **legeris** (et non *legris*, absent des dictionnaires).
Sources : Wiktionnaire EN https://en.wiktionary.org/wiki/lego#Latin + Wiktionnaire FR https://fr.wiktionary.org/wiki/Conjugaison:latin/lego , corroboré par Cactus2000 et Dicolatin.

## Pièges

- **Pas de macrons** (ā ē ī ō ū) dans le PDF : les polices de base de reportlab ne les rendent pas → carrés noirs. Tout est écrit sans macrons.
- **Marges** : 1,3 cm latérales pour faire tenir 7 colonnes.
- Cas des cellules longues : retour à la ligne dans la cellule — normal, normaliser les espaces avant comparaison.

## Scripts liés

- `gen_legere.py` : fiches d'exercices directes et inverses — voir `comment_generer_des_fiches_dexercices.md`.
