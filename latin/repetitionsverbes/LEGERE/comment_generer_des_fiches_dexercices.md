# Comment regénérer les fiches d'exercice LEGERE

Ce repertoire contient le script `gen_legere.py` qui genere automatiquement des fiches d'exercice de conjugaison latine pour le verbe **LEGERE** (3e conjugaison, recueillir ; lire), **voix active ET voix passive**. Script **autonome** (donnees verifiees le 16 nov. 2026, voir plus bas).

## Sorties

Chaque execution produit dans le repertoire du script (ou le repertoire passe en argument) :

- **5 fichiers classiques** (`legere1.pdf` a `legere5.pdf`) : l'eleve doit conjuguer LEGERE selon la personne, le temps **et la voix** (les temps passifs portent la mention « passif ») donnes. 30 questions par fiche, 3 pages A4 (questions + lignes a completer + correction en 2 colonnes). Generation : `python3 gen_legere.py direct`.
- **Fichiers inverses** (`reverse_legere1.pdf` ...) : l'eleve voit la forme latine et doit identifier le mode, le temps, **la voix**, la personne et la traduction en francais. 30 questions par fiche, 3 pages A4. Generation : `python3 gen_legere.py reverse`.
- **`reverse_legere_TF_1.pdf` a `reverse_legere_TF_5.pdf`** (serie livree) : tirage au hasard parmi **TOUTES les formes** (indicatif, subjonctif, imperatif, infinitif, participe, supin), 30 questions : **10 actives, 20 passives**, correction exhaustive sur page separee. **Chaque fiche TF contient d'office** l'imperatif actif (*lege* / *legite*) et passif (*legere* / *legimini*) ainsi que les infinitifs present (*legere* actif, *legi* passif) et parfait (*legisse* actif, *lectum esse* passif) ; les autres formes sont tirees au hasard. Generation : `python3 gen_legere.py TF_1 TF_2 TF_3 TF_4 TF_5`.
- **`reverse_legere_NF_1..5.pdf`** (non flechis) : imperatif + infinitif + participe + supin, **15 questions = tout le pool (8 actives / 7 passives)** — le passif *legere* (imperatif 2e sg) est graphiquement identique a l'actif *legere* (infinitif) et n'est pose qu'une fois (correction a 5 analyses). Generation : `python3 gen_legere.py NF_1 ... NF_5`.
- **`reverse_legere_complet.pdf`** : les **123 formes uniques**, classees alphabetiquement, questions a completer puis correction en tableau 2 colonnes indiquant **toutes** les analyses possibles des formes ambigues. Generation : `python3 gen_legere.py complet`.
- Saveurs `30_N...` (ind. + subj. + imperatif) et `IS_N...` (ind. + subj. seulement), 30 formes (10 actives / 20 passives) : `python3 gen_legere.py 30_1 30_2 ...` / `IS_1 ...`.

A la racine : `conjugaison_legere_complet.pdf` (tableau complet, genere par `gen_tableau_legere.py` — voir `comment_generer_tableau_conjug_legere.md`).

## Lancement (environnement)

```bash
env -i PATH=/usr/bin:/bin HOME=$HOME LANG=C.UTF-8 \
  /home/hermes/.hermes/hermes-agent/venv/bin/python3 gen_legere.py TF_1 TF_2 TF_3 TF_4 TF_5
```

⚠️ Lancer avec un **environnement propre** (venv Hermes + `env -i`) : sinon un PIL casse herite d'un autre environnement est importe et reportlab echoue (`ImportError: cannot import name '_imaging' from 'PIL'`).

## Prompt a copier dans une nouvelle session Hermes

```
Regenere les fichiers d'exercice de conjugaison latine pour le verbe LEGERE (actif et passif).
Le script de generation est ici :
/home/hermes/nasdcsr/CTR/CI/DCSR/abarenco/default/D2c/hermes/lapo/latin/repetitionsverbes/LEGERE/gen_legere.py

Produire dans le meme repertoire :
- 5 fichiers legere1.pdf a legere5.pdf (exercice direct, 30 questions, 3 pages A4) : argument `direct`
- 5 fichiers reverse_legere_TF_1..5.pdf (serie livree) : arguments `TF_1 TF_2 TF_3 TF_4 TF_5`
- reverse_legere_complet.pdf : argument `complet`
Regles reverse : doublets de 2e sg passif en une seule variante tiree au hasard
(jamais les deux), aucune forme graphique posee deux fois par fiche.
Executez avec l'interpreter du venv Hermes en environnement propre :
env -i PATH=/usr/bin:/bin HOME=$HOME LANG=C.UTF-8 /home/hermes/.hermes/hermes-agent/venv/bin/python3
```

## Temps verbaux couverts

**Indicatif actif** : present, imparfait, parfait, plus-que-parfait, futur simple, futur anterieur
**Subjonctif actif** : present, imparfait, parfait, plus-que-parfait
**Indicatif passif** : les 6 memes temps (parfaits = lectus, -a, -um + sum/eram/ero)
**Subjonctif passif** : les 4 memes temps (parfaits = lectus, -a, -um + sim/essem)
**Infinitifs** : present actif *legere* (lire), passe actif *legisse* (avoir lu), futur actif *lecturus, -a, -um esse* ; present passif *legi* (être lu(e)), passe passif *lectum esse* (avoir été lu(e)), futur passif *lectum iri* (devoir être lu(e))
**Imperatif present** : actif *lege* / *legite* ; passif *legere* / *legimini*
**Participe** : present actif *legens, legentis* (lisant), futur actif *lecturus, -a, -um* ; futur passif/gerondif *legendus, -a, -um* (devant être lu(e)), parfait passif *lectus, -a, -um* (lu(e), ayant été lu(e)).
**Supin** : accusatif *lectum* (pour lire), ablatif *lectu* (à être lu(e) (ex. facilis lectu)).
**Variante** : 3e pl. parfait actif *legerunt / legere* (variante « longue » courante en poesie).

Au total : 136 entrees, **123 formes uniques** (les homographies sans macrons fusionnent).

## Formes ambigues

Le script detecte automatiquement les formes ambigues (ex. *legeris* = Ind. futur ant. 2e sg / Subj. parfait 2e sg, idem *legerimus/legeritis/legerint*) et les mentionne dans la correction avec toutes les possibilites et leurs traductions.

2e personne du singulier des temps simples du passif : les deux variantes existent (legere = legeris ; legebare = legebaris ; legere = legeris ; legare = legaris ; legerere = legereris). Dans les fiches **reverse**, une seule des deux variantes est affichee (tiree au hasard, jamais les deux) ; la variante evitee si elle collerait avec une autre forme de la fiche. Le tableau, lui, affiche les deux.
La forme nue *legere* est quintuple : Inf. present actif / Imperatif present 2e sg passif / Ind. present passif 2e sg / Ind. futur passif 2e sg / 3e pl. parfait (5 analyses) — sans macrons, tout se confond.

## Verification des formes

Les 20 temps/voix + infinitifs + imperatifs + participes + supins ont ete verifies le **16 nov. 2026** par deux sous-agents independants (un par dictionnaire) : deux corrections ont été apportées après validation : présent actif 2e pl. **legitis** (et non *legistis*, réservé au parfait) et variante passive 2e sg. **legeris** (et non *legris*, absent des dictionnaires).
Points confirmes :
    - parfait **legi** (syncope *legisti/legistis* confirmée) ; 3e pl. **legerunt** avec variante « longue » **legere** (lēgēre) — homographie avec l'infinitif ;
    - homographe quintuple **legere** : infinitif présent actif, impératif présent passif 2e sg, indicatif présent passif 2e sg (legĕre), indicatif futur passif 2e sg (legēre), 3e pl. parfait (lēgēre) — 5 analyses dans la correction ;
    - homographies **legi** (inf. passif / parfait 1re sg), **legit** et **legimus** (présent + parfait) ;
    - supins **lectum / lectu** attestés (type *facilis lectu*) ; gérondif **legendus** (variante rare *legundus* non retenue) ;
    - subjonctif imparfait français : « que je **lusse**, qu'il **lût** » (et non « lisse », qui vient de *lisser*).
Sources :
- **Wiktionnaire anglais**, entree « lego » : https://en.wiktionary.org/wiki/lego#Latin ;
- **Wiktionnaire francophone**, table de conjugaison : https://fr.wiktionary.org/wiki/Conjugaison:latin/lego ;
- corrobore par Cactus2000 (latin.cactus2000.de) et Dicolatin (dicolatin.com).

## Particularités du gabarit

- Séries disponibles : direct/reverse/30/IS/NF/TF/complet, avec fusion des homographies via `_AMBIG`.
- Doublets passifs et variantes de parfait propres au verbe geres par la table `_AMBIG` du script.
- 3e pl. parfait actif stockee en doublet « legerunt / legere ».
