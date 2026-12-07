# Comment regénérer les fiches d'exercice DELERE

Ce repertoire contient le script `gen_delere.py` qui genere automatiquement des fiches d'exercice de conjugaison latine pour le verbe **DELERE** (2e conjugaison, détruire, effacer), **voix active ET voix passive**. Script **autonome** (donnees verifiees le 16 nov. 2026, voir plus bas).

## Sorties

Chaque execution produit dans le repertoire du script (ou le repertoire passe en argument) :

- **5 fichiers classiques** (`delere1.pdf` a `delere5.pdf`) : l'eleve doit conjuguer DELERE selon la personne, le temps **et la voix** (les temps passifs portent la mention « passif ») donnes. 30 questions par fiche, 3 pages A4 (questions + lignes a completer + correction en 2 colonnes). Generation : `python3 gen_delere.py direct`.
- **Fichiers inverses** (`reverse_delere1.pdf` ...) : l'eleve voit la forme latine et doit identifier le mode, le temps, **la voix**, la personne et la traduction en francais. 30 questions par fiche, 3 pages A4. Generation : `python3 gen_delere.py reverse`.
- **`reverse_delere_TF_1.pdf` a `reverse_delere_TF_5.pdf`** (serie livree) : tirage au hasard parmi **TOUTES les formes** (indicatif, subjonctif, imperatif, infinitif, participe, supin), 30 questions : **10 actives, 20 passives**, correction exhaustive sur page separee. **Chaque fiche TF contient d'office** l'imperatif actif (*dele* / *delete*) et passif (*delere* / *delimini*) ainsi que les infinitifs present (*delere* actif, *deleri* passif) et parfait (*delevisse* actif, *deletum esse* passif) ; les autres formes sont tirees au hasard. Generation : `python3 gen_delere.py TF_1 TF_2 TF_3 TF_4 TF_5`.
- **`reverse_delere_NF_1..5.pdf`** (non flechis) : imperatif + infinitif + participe + supin, **15 questions = tout le pool (8 actives / 7 passives)** — le passif *delere* (imperatif 2e sg) est graphiquement identique a l'actif *delere* (infinitif) et n'est pose qu'une fois (correction a 3 analyses). Generation : `python3 gen_delere.py NF_1 ... NF_5`.
- **`reverse_delere_complet.pdf`** : les **129 formes uniques**, classees alphabetiquement, questions a completer puis correction en tableau 2 colonnes indiquant **toutes** les analyses possibles des formes ambigues. Generation : `python3 gen_delere.py complet`.
- Saveurs `30_N...` (ind. + subj. + imperatif) et `IS_N...` (ind. + subj. seulement), 30 formes (10 actives / 20 passives) : `python3 gen_delere.py 30_1 30_2 ...` / `IS_1 ...`.

A la racine : `conjugaison_delere_complet.pdf` (tableau complet, genere par `gen_tableau_delere.py` — voir `comment_generer_tableau_conjug_delere.md`).

## Lancement (environnement)

```bash
env -i PATH=/usr/bin:/bin HOME=$HOME LANG=C.UTF-8 \
  /home/hermes/.hermes/hermes-agent/venv/bin/python3 gen_delere.py TF_1 TF_2 TF_3 TF_4 TF_5
```

⚠️ Lancer avec un **environnement propre** (venv Hermes + `env -i`) : sinon un PIL casse herite d'un autre environnement est importe et reportlab echoue (`ImportError: cannot import name '_imaging' from 'PIL'`).

## Prompt a copier dans une nouvelle session Hermes

```
Regenere les fichiers d'exercice de conjugaison latine pour le verbe DELERE (actif et passif).
Le script de generation est ici :
/home/hermes/nasdcsr/CTR/CI/DCSR/abarenco/default/D2c/hermes/lapo/latin/repetitionsverbes/DELERE/gen_delere.py

Produire dans le meme repertoire :
- 5 fichiers delere1.pdf a delere5.pdf (exercice direct, 30 questions, 3 pages A4) : argument `direct`
- 5 fichiers reverse_delere_TF_1..5.pdf (serie livree) : arguments `TF_1 TF_2 TF_3 TF_4 TF_5`
- reverse_delere_complet.pdf : argument `complet`
Regles reverse : doublets de 2e sg passif en une seule variante tiree au hasard
(jamais les deux), aucune forme graphique posee deux fois par fiche.
Executez avec l'interpreter du venv Hermes en environnement propre :
env -i PATH=/usr/bin:/bin HOME=$HOME LANG=C.UTF-8 /home/hermes/.hermes/hermes-agent/venv/bin/python3
```

## Temps verbaux couverts

**Indicatif actif** : present, imparfait, parfait, plus-que-parfait, futur simple, futur anterieur
**Subjonctif actif** : present, imparfait, parfait, plus-que-parfait
**Indicatif passif** : les 6 memes temps (parfaits = deletus, -a, -um + sum/eram/ero)
**Subjonctif passif** : les 4 memes temps (parfaits = deletus, -a, -um + sim/essem)
**Infinitifs** : present actif *delere* (détruire), passe actif *delevisse* (avoir détruit), futur actif *deleturus, -a, -um esse* ; present passif *deleri* (être détruit(e)), passe passif *deletum esse* (avoir été détruit(e)), futur passif *deletum iri* (devoir être détruit(e))
**Imperatif present** : actif *dele* / *delete* ; passif *delere* / *delimini*
**Participe** : present actif *delens, delentis* (détruisant), futur actif *deleturus, -a, -um* ; futur passif/gerondif *delendus, -a, -um* (devant être détruit(e)), parfait passif *deletus, -a, -um* (détruit(e), ayant été détruit(e)).
**Supin** : accusatif *deletum* (pour détruire), ablatif *deletu* (à être détruit(e)).
**Variante** : 3e pl. parfait actif *deleverunt / delevere* (variante « longue » courante en poesie).

Au total : 136 entrees, **129 formes uniques** (les homographies sans macrons fusionnent).

## Formes ambigues

Le script detecte automatiquement les formes ambigues (ex. *deleveris* = Ind. futur ant. 2e sg / Subj. parfait 2e sg, idem *deleverimus/deleveritis/deleverint*) et les mentionne dans la correction avec toutes les possibilites et leurs traductions.

2e personne du singulier des temps simples du passif : les deux variantes existent (delere = deleris ; delebare = delebaris ; delebere = deleberis ; deleare = delearis ; delerere = delereris). Dans les fiches **reverse**, une seule des deux variantes est affichee (tiree au hasard, jamais les deux) ; la variante evitee si elle collerait avec une autre forme de la fiche. Le tableau, lui, affiche les deux.
La forme nue *delere* est triple : Inf. present actif / Imperatif present 2e sg passif / Ind. present passif 2e sg (3 analyses) — sans macrons, tout se confond.

## Verification des formes

Les 20 temps/voix + infinitifs + imperatifs + participes + supins ont ete verifies le **16 nov. 2026** par deux sous-agents independants (un par dictionnaire) : la validation a fait tomber le thème fantôme « delit- » : *delitus, delitum, deliturus* appartiennent à **delinō** (enduire), pas à *deleō*. Tout le système du supin a été mis sur « delet- » ; le subjonctif plus-que-parfait 3e pl. corrigé en **delevissent** (et non *delevisissent*).
Points confirmes :
    - parfait **delevi** régulier ; 3e pl. **deleverunt** avec variante « longue » **delevere** (dēlēvēre) ;
    - supin **deletum / deletū** attestés ; participe futur **deleturus** ; infinitif futur passif **deletum iri** (pas *delitum iri*) ;
    - participe présent **delens, delentis** rare mais attesté (Wiktionnaire EN + FR, Dicolatin) — conservé ;
    - indicatif présent passif 3e sg = **deletur** (ne pas confondre avec le subjonctif *deleatur*) ;
    - traduction de référence « détruire, effacer » validée (le sens premier est « effacer, biffer »).
Sources :
- **Wiktionnaire anglais**, entree « deleo » : https://en.wiktionary.org/wiki/deleo#Latin ;
- **Wiktionnaire francophone**, table de conjugaison : https://fr.wiktionary.org/wiki/Conjugaison:latin/deleo ;
- corrobore par Cactus2000 (latin.cactus2000.de) et Dicolatin (dicolatin.com).

## Particularités du gabarit

- Séries disponibles : direct/reverse/30/IS/NF/TF/complet, avec fusion des homographies via `_AMBIG`.
- Doublets passifs et variantes de parfait propres au verbe geres par la table `_AMBIG` du script.
- 3e pl. parfait actif stockee en doublet « deleverunt / delevere ».
