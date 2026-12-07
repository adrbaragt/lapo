# Comment générer le tableau de conjugaison complet AMARE

Le script `gen_tableau_amare.py` (même répertoire) génère **`conjugaison_amare_complet.pdf`** : le tableau de conjugaison complet du verbe **AMARE** (1re conjugaison, « aimer ») l'**indicatif** (6 temps), au **subjonctif** (4 temps), à l'**infinitif**, à l'**impératif** et au **participe**, pour les **voix active et passive**.

## Résultat attendu

PDF A4 de **2 pages** :

- **Page 1 — voix ACTIVE** : dans l'ordre « INDICATIF — voix active » (6 temps), « SUBJONCTIF — voix active » (4 temps), « IMPÉRATIF PRÉSENT — voix active » (*ama* / *amate*), « INFINITIF — voix active » (présent *amare*, parfait *amavisse*, futur *amaturus, -a, -um esse*) « PARTICIPE — voix active » (présent *amans, amantis*, futur *amaturus, -a, -um*, parfait inexistant) et « SUPIN — voix active » (accusatif *amatum*, pour aimer).
- **Page 2 — voix PASSIVE** : les mêmes rubriques au passif (6 + 4 temps, infinitif *amari* / *amatum esse* / *amatum iri*, impératif *amare* / *amamini*, PARTICIPE — voix passive : présent inexistant, futur/gérondif *amandus, -a, -um*, parfait *amatus, -a, -um* ; **pas de rubrique SUPIN au passif** (le supin *amatu* a ete retire du tableau sur demande, il reste dans les fiches d'exercices), suivies des notes de bas de page : accord du participe des parfaits passifs, variantes de la 2e sg (*amare = amaris*, *amabere = amaberis*, *amarere = amareris*) — dans le tableau les DEUX variantes restent affichees (la regle de la variante unique ne s'applique qu'aux fiches reverse), source.
- Aux rubriques INFINITIF et PARTICIPE, la **traduction française en italique** apparaît sous chaque forme latine (l'impératif n'a pas de traduction affichée).
- Dans les tableaux conjugués : **lignes = personnes** (je, tu, il/elle, nous, vous, ils/elles), **colonnes = temps** ; à l'infinitif les lignes sont présent/passé/futur, à l'impératif tu/vous, au participe présent/futur/parfait (les cases inexistantes portent « — (n'existe pas) »).

Parfaits passifs = périphrases *amatus, -a, -um* + *sum / eram / ero / sim / essem* (formes masculines affichées ; l'accord féminin/pluriel est indiqué en note).

## Étapes

1. **Prérequis** : `reportlab` et `pypdf` (tous deux dans le venv Hermes).
2. **Exécuter** (le répertoire de sortie optionnel en argument, défaut = répertoire du script) :
   ```bash
   /home/hermes/.hermes/hermes-agent/venv/bin/python3 gen_tableau_amare.py [repertoire_sortie]
   ```
   ⚠️ Lancer avec un **environnement propre** (`env` minimal `{PATH, HOME, LANG}` depuis Python, ou `env -i` depuis le shell) : sinon un PIL cassé hérité d'un autre environnement est importé et `reportlab` échoue avec `ImportError: cannot import name '_imaging' from 'PIL'`.
3. **Vérifier** avec pypdf :
   ```python
   from pypdf import PdfReader
   import re
   t = PdfReader("conjugaison_amare_complet.pdf")
   assert len(t.pages) == 2
   full = re.sub(r"\s+", " ", " ".join(p.extract_text() for p in t.pages))
   for probe in ["INDICATIF — voix active", "INDICATIF — voix passive",
                 "SUBJONCTIF — voix active", "SUBJONCTIF — voix passive",
                 "amabor", "amabuntur", "amarentur", "amatus essem", "amati simus",
                 "INFINITIF — voix active", "amavisse", "amari", "amatum esse", "amaturus, -a, -um esse", "amatum iri",
                 "PARTICIPE — voix active", "amans, amantis", "PARTICIPE — voix passive", "amandus, -a, -um", "amatus, -a, -um",
                 "SUPIN", "amatum", "pour aimer",
                 "IMPÉRATIF PRÉSENT — voix passive", "amamini"]:
       assert probe in full, probe
   assert "SUPIN — voix passive" not in full   # supin passif retire
   assert "■" not in full   # pas de glyphes manquants
   ```

## Vérification des formes

Les 20 temps/voix + infinitifs + impératifs + participes ont été vérifiés le 11 oct. 2026 sur le **Wiktionnaire latin, entrée « amo »** (https://en.wiktionary.org/wiki/amo#Latin) — impératifs *amā/amāte* (actif), *amāre/amāminī* (passif) ; infinitifs *amāre/amāvisse/amātūrum esse* (actif), *amārī/amātum esse/amātum īrī* (passif) :
- passif simple : *amor, amāre/amāris, amatur, amamur, amamini, amantur* ; *amabar(-ris)* ; *amabor, amābēre/amābēris, amabitur, …* ; *amer(-ris)* ; *amarēre/amarēris* (subj. imparfait) ;
- passif périphrastique : *amātus* + présent/imparfait/futur de *sum* (indicatif) et subjonctif présent/imparfait de *sum* (subjonctif).

## Pièges

- **Pas de macrons** (ā ē ī ō ū) dans le PDF : les polices de base (Times/Helvetica) de reportlab ne les rendent pas → carrons noirs à l'affichage. Les formes longues sont écrites sans macrons, comme dans les fiches d'exercices.
- **Marges** : 1,3 cm latérales pour faire tenir 7 colonnes (18,4 cm sur A4 21 cm).
- Les tableaux de cellules longues (*amatus essem*) passent à la ligne dans la cellule — normal, la vérification doit normaliser les espaces avant de comparer.

## Adapter à un autre verbe

Tout est dans le dictionnaire `DATA` en tête de script : `{voix: {MODE: [(nom_temps, [6 formes par personne]), …]}}` — les lignes personnes sont générées automatiquement — et `EXTRA` : `{voix: [(titre, [(label_ligne, forme), traduction_fr_ou_None]), …]}` pour imperatif, infinitif, participe (et supin, actif seulement). Pour un verbe de la 2e/3e/4e conjugaison, changer les titres (parfait = *monitus sum* etc.) et les notes.

## Scripts liés

- `gen_amare.py` : fiches d'exercices directes et inverses (actif + passif) — voir `comment_generer_des_fiches_dexercices.md`.
- `generate_amare.py` : ancien générateur, **supprimé** (doublon de `gen_amare.py`).
