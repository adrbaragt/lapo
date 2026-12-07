# Comment générer le tableau de conjugaison complet CAPERE

Le script `gen_tableau_capere.py` (même répertoire) génère **`conjugaison_capere_complet.pdf`** : le tableau de conjugaison complet du verbe **CAPERE** (3e conjugaison à thème en -io, prendre, saisir) à l'**indicatif** (6 temps), au **subjonctif** (4 temps), à l'**infinitif**, à l'**impératif** et au **participe**, pour les **voix active et passive**. Script **autonome** (gabarit interne) avec une rubrique SUPIN ajoutée côté passif, pour l'ablatif.

## Résultat attendu

PDF A4 de **2 pages** :

- **Page 1 — voix ACTIVE** : INDICATIF (6 temps, parfait 3e pl. « ceperunt / cepere »), SUBJONCTIF (4 temps), IMPÉRATIF PRÉSENT (*cape* / *capite*), INFINITIF (présent *capere*, parfait *cepisse*, futur *capturus, -a, -um esse*), PARTICIPE (présent *capiens, capientis*, futur *capturus, -a, -um*, parfait inexistant) et SUPIN (accusatif *captum*).
- **Page 2 — voix PASSIVE** : les mêmes rubriques au passif (parfaits = périphrases *captus, -a, -um* + sum/eram/ero/sim/essem, formes masculines affichées ; impératif *capere* / *capimini* ; infinitif *capi* / *captum esse* / *captum iri* ; participe : présent inexistant, futur/gérondif *capiendus, -a, -um*, parfait *captus, -a, -um*), **plus la rubrique SUPIN (ablatif *captu*)**, puis les notes de bas de page : accord des parfaits passifs, variantes de 2e sg (capere = caperis ; capiebare = capiebaris ; capiere = capieris ; capiare = capiaris ; caperere = capereris) — dans le tableau les DEUX variantes restent affichées — variante « longue » *cepere*, note propre au verbe, source.
- Aux rubriques INFINITIF et PARTICIPE, la **traduction française en italique** sous chaque forme latine. Dans les tableaux INDICATIF et SUBJONCTIF (actif et passif), la traduction française de la **forme en « je »** apparaît en italique sous le nom de chaque temps (ex. « je prends » sous Présent, « je suis pris(e) » au passif).
- Dans les tableaux conjugués : **lignes = personnes**, **colonnes = temps**.

## Étapes

1. **Prérequis** : `reportlab` et `pypdf` (venv Hermes).
2. **Exécuter** (répertoire de sortie optionnel, défaut = répertoire du script) :
   ```bash
   env -i PATH=/usr/bin:/bin HOME=$HOME LANG=C.UTF-8 \
     /home/hermes/.hermes/hermes-agent/venv/bin/python3 gen_tableau_capere.py [repertoire_sortie]
   ```
   ⚠️ Environnement propre (`env -i` avec {PATH, HOME, LANG}) obligatoire (PIL cassé sinon).
3. **Vérifier** avec pypdf :
   ```python
   from pypdf import PdfReader
   import re
   t = PdfReader("conjugaison_capere_complet.pdf")
   assert len(t.pages) == 2
   full = re.sub(r"\s+", " ", " ".join(p.extract_text() for p in t.pages))
   for probe in ["INDICATIF — voix active", "INDICATIF — voix passive",
                 "SUBJONCTIF — voix active", "SUBJONCTIF — voix passive",
                 "capio", "capior", "caperentur", "captus sum",
                 "ceperunt / cepere", "je prends",
                 "INFINITIF — voix active", "cepisse", "PARTICIPE — voix passive",
                 "capiendus, -a, -um", "captus, -a, -um", "SUPIN", "captum", "captu"]:
       assert probe in full, probe
   assert "■" not in full and not re.search(r"[āēīōū]", full)  # ni glyphes manquants ni macrons
    assert "Présent je prends" in full          # forme en « je » sous l'en-tete du temps
    assert "Présent je suis pris(e)" in full     # idem, voix passive
   ```

## Vérification des formes

Même validation que les fiches (16 nov. 2026, deux agents indépendants) : **aucune erreur** sur ~120 formes vérifiées ; le génitif du participe présent est **capientis** (e bref — le macron de « capiēntis » n'existe qu'au nominatif *capiēns*). Piège confirmé : le futur passif 2e sg est **capiere/capieris**, distinct du présent **capere/caperis** (homographe de l'infinitif).
Sources : Wiktionnaire EN https://en.wiktionary.org/wiki/capio#Latin + Wiktionnaire FR https://fr.wiktionary.org/wiki/Conjugaison:latin/capio , corroboré par Cactus2000 et Dicolatin.

## Pièges

- **Pas de macrons** (ā ē ī ō ū) dans le PDF : les polices de base de reportlab ne les rendent pas → carrés noirs. Tout est écrit sans macrons.
- **Marges** : 1,3 cm latérales pour faire tenir 7 colonnes.
- Cas des cellules longues : retour à la ligne dans la cellule — normal, normaliser les espaces avant comparaison.

## Scripts liés

- `gen_capere.py` : fiches d'exercices directes et inverses — voir `comment_generer_des_fiches_dexercices.md`.
