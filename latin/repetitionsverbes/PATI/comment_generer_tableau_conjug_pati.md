# Comment générer le tableau de conjugaison complet PATI

Le script `gen_tableau_pati.py` (même répertoire) génère **`conjugaison_pati_complet.pdf`** : le tableau de conjugaison complet du verbe **PATI** (patior, pateris, pati, passus sum), verbe déponent de la 3e conjugaison mixte (-io), « souffrir, endurer, supporter ». Verbe **déponent** : désinences passives, sens actif. Script **autonome** (gabarit interne, même style que AUDIRE).

## Résultat attendu

PDF A4 de **2 pages** :

- **Page 1 — SYSTÈME PRÉSENT (FORMES PASSIVES, SENS ACTIF)** : INDICATIF (Présent, Imparfait, Futur simple), SUBJONCTIF (Présent, Imparfait), IMPÉRATIF PRÉSENT (*patere* / *patimini*), INFINITIF (présent *pati*, parfait *passus, -a, -um esse*, futur *passurus, -a, -um esse*).
- **Page 2 — SYSTÈME PARFAIT (PARTICIPE + SUM)** : INDICATIF (Parfait, Plus-que-parfait, Futur antérieur — périphrases *patiorus, -a, -um* + sum/eram/ero, formes masculines affichées ; accord avec le sujet en note), SUBJONCTIF (Parfait, Plus-que-parfait), PARTICIPE (présent *patiens, patientis*, futur *passurus, -a, -um*, parfait *passus, -a, -um*), GÉRONDIF & SUPIN (*patiendum*, *patiendus, -a, -um*, supin acc. *passum*, abl. *passu*), puis les notes de bas de page : déponence et accord, variantes de 2e sg, variantes d'infinitif, source.
- Aux rubriques INFINITIF, PARTICIPE et GÉRONDIF & SUPIN, la **traduction française en italique** sous chaque forme latine ; dans INDICATIF et SUBJONCTIF, la traduction de la forme en « je » sous le nom de chaque temps.
- Dans les tableaux conjugués : **lignes = personnes**, **colonnes = temps**.

## Étapes

1. **Prérequis** : `reportlab` (venv Hermes).
2. **Exécuter** (répertoire de sortie optionnel, défaut = répertoire du script) :
   ```bash
   env -i PATH=/usr/bin:/bin HOME=$HOME LANG=C.UTF-8 \
     /home/hermes/.hermes/hermes-agent/venv/bin/python3 gen_tableau_pati.py [repertoire_sortie]
   ```
3. **Vérifier** avec pypdf : 2 pages, formes-sondes présentes (ex. 1re pl. présent, 3e pl. parfait, gérondif, supin), **ni macrons ni glyphes manquants**.

## Vérification des formes

Toutes les formes ont été vérifiées le 23 déc. 2026 sur le Wiktionnaire : table de conjugaison EN (entrée « patior », https://en.wiktionary.org/wiki/patior) et table FR (https://fr.wiktionary.org/wiki/Conjugaison:latin/patior). Le contrôle est **automatique** : le métagénérateur `/tmp/opencode/gen_deponent_tables.py` compare chaque forme latine des tableaux aux cellules des deux tables et fait échouer la génération si une forme manque.

## Pièges

- **Pas de macrons** (ā ē ī ō ū) dans le PDF : les polices de base de reportlab ne les rendent pas → carrés noirs. Tout est écrit sans macrons.
- Le **système parfait** est une périphrase (participe + sum) : seule la forme masculine est affichée dans le tableau, l'accord ( feminine/pluriel ) est rappelé en note.
- Pas de voix passive pour ces verbes (les formes passives SONT les formes du verbe, à sens actif).
