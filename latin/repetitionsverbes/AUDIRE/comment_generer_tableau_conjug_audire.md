# Comment générer le tableau de conjugaison complet AUDIRE

Le script `gen_tableau_audire.py` (même répertoire) génère **`conjugaison_audire_complet.pdf`** : le tableau de conjugaison complet du verbe **AUDIRE** (4e conjugaison, entendre, écouter) à l'**indicatif** (6 temps), au **subjonctif** (4 temps), à l'**infinitif**, à l'**impératif** et au **participe**, pour les **voix active et passive**. Script **autonome** (gabarit interne) avec une rubrique SUPIN ajoutée côté passif, pour l'ablatif.

## Résultat attendu

PDF A4 de **2 pages** :

- **Page 1 — voix ACTIVE** : INDICATIF (6 temps, parfait 3e pl. « audiverunt / audivere »), SUBJONCTIF (4 temps), IMPÉRATIF PRÉSENT (*audi* / *audite*), INFINITIF (présent *audire*, parfait *audivisse*, futur *auditurus, -a, -um esse*), PARTICIPE (présent *audiens, audientis*, futur *auditurus, -a, -um*, parfait inexistant) et SUPIN (accusatif *auditum*).
- **Page 2 — voix PASSIVE** : les mêmes rubriques au passif (parfaits = périphrases *auditus, -a, -um* + sum/eram/ero/sim/essem, formes masculines affichées ; impératif *audire* / *audimini* ; infinitif *audiri* / *auditum esse* / *auditum iri* ; participe : présent inexistant, futur/gérondif *audiendus, -a, -um*, parfait *auditus, -a, -um*), **plus la rubrique SUPIN (ablatif *auditu*)**, puis les notes de bas de page : accord des parfaits passifs, variantes de 2e sg (audire = audiris ; audiebare = audiebaris ; audiere = audieris ; audiare = audiaris ; audirere = audireris) — dans le tableau les DEUX variantes restent affichées — variante « longue » *audivere*, note propre au verbe, source.
- Aux rubriques INFINITIF et PARTICIPE, la **traduction française en italique** sous chaque forme latine. Dans les tableaux INDICATIF et SUBJONCTIF (actif et passif), la traduction française de la **forme en « je »** apparaît en italique sous le nom de chaque temps (ex. « j'entends » sous Présent, « je suis entendu(e) » au passif).
- Dans les tableaux conjugués : **lignes = personnes**, **colonnes = temps**.

## Étapes

1. **Prérequis** : `reportlab` et `pypdf` (venv Hermes).
2. **Exécuter** (répertoire de sortie optionnel, défaut = répertoire du script) :
   ```bash
   env -i PATH=/usr/bin:/bin HOME=$HOME LANG=C.UTF-8 \
     /home/hermes/.hermes/hermes-agent/venv/bin/python3 gen_tableau_audire.py [repertoire_sortie]
   ```
   ⚠️ Environnement propre (`env -i` avec {PATH, HOME, LANG}) obligatoire (PIL cassé sinon).
3. **Vérifier** avec pypdf :
   ```python
   from pypdf import PdfReader
   import re
   t = PdfReader("conjugaison_audire_complet.pdf")
   assert len(t.pages) == 2
   full = re.sub(r"\s+", " ", " ".join(p.extract_text() for p in t.pages))
   for probe in ["INDICATIF — voix active", "INDICATIF — voix passive",
                 "SUBJONCTIF — voix active", "SUBJONCTIF — voix passive",
                 "audio", "audior", "audirentur", "auditus sum",
                 "audiverunt / audivere", "j'entends",
                 "INFINITIF — voix active", "audivisse", "PARTICIPE — voix passive",
                 "audiendus, -a, -um", "auditus, -a, -um", "SUPIN", "auditum", "auditu"]:
       assert probe in full, probe
   assert "■" not in full and not re.search(r"[āēīōū]", full)  # ni glyphes manquants ni macrons
    assert "Présent j'entends" in full          # forme en « je » sous l'en-tete du temps
    assert "Présent je suis entendu(e)" in full     # idem, voix passive
   ```

## Vérification des formes

Même validation que les fiches (16 nov. 2026, deux agents indépendants) : **aucune erreur** dans la liste soumise (deux agents indépendants d'accord). Le Wiktionnaire francophone affiche une **coquille** à l'imparfait passif (« audēbar ») : la forme correcte est bien **audiebar**, confirmée par Cactus2000 et Dicolatin — conservée telle quelle.
Sources : Wiktionnaire EN https://en.wiktionary.org/wiki/audio#Latin + Wiktionnaire FR https://fr.wiktionary.org/wiki/Conjugaison:latin/audio , corroboré par Cactus2000 et Dicolatin.

## Pièges

- **Pas de macrons** (ā ē ī ō ū) dans le PDF : les polices de base de reportlab ne les rendent pas → carrés noirs. Tout est écrit sans macrons.
- **Marges** : 1,3 cm latérales pour faire tenir 7 colonnes.
- Cas des cellules longues : retour à la ligne dans la cellule — normal, normaliser les espaces avant comparaison.

## Scripts liés

- `gen_audire.py` : fiches d'exercices directes et inverses — voir `comment_generer_des_fiches_dexercices.md`.
