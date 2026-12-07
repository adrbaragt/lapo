# Comment regénérer les fiches d'exercice CAPERE

Ce repertoire contient le script `gen_capere.py` qui genere automatiquement des fiches d'exercice de conjugaison latine pour le verbe **CAPERE** (3e conjugaison à thème en -io, prendre, saisir), **voix active ET voix passive**. Script **autonome** (donnees verifiees le 16 nov. 2026, voir plus bas).

## Sorties

Chaque execution produit dans le repertoire du script (ou le repertoire passe en argument) :

- **5 fichiers classiques** (`capere1.pdf` a `capere5.pdf`) : l'eleve doit conjuguer CAPERE selon la personne, le temps **et la voix** (les temps passifs portent la mention « passif ») donnes. 30 questions par fiche, 3 pages A4 (questions + lignes a completer + correction en 2 colonnes). Generation : `python3 gen_capere.py direct`.
- **Fichiers inverses** (`reverse_capere1.pdf` ...) : l'eleve voit la forme latine et doit identifier le mode, le temps, **la voix**, la personne et la traduction en francais. 30 questions par fiche, 3 pages A4. Generation : `python3 gen_capere.py reverse`.
- **`reverse_capere_TF_1.pdf` a `reverse_capere_TF_5.pdf`** (serie livree) : tirage au hasard parmi **TOUTES les formes** (indicatif, subjonctif, imperatif, infinitif, participe, supin), 30 questions : **10 actives, 20 passives**, correction exhaustive sur page separee. **Chaque fiche TF contient d'office** l'imperatif actif (*cape* / *capite*) et passif (*capere* / *capimini*) ainsi que les infinitifs present (*capere* actif, *capi* passif) et parfait (*cepisse* actif, *captum esse* passif) ; les autres formes sont tirees au hasard. Generation : `python3 gen_capere.py TF_1 TF_2 TF_3 TF_4 TF_5`.
- **`reverse_capere_NF_1..5.pdf`** (non flechis) : imperatif + infinitif + participe + supin, **15 questions = tout le pool (8 actives / 7 passives)** — le passif *capere* (imperatif 2e sg) est graphiquement identique a l'actif *capere* (infinitif) et n'est pose qu'une fois (correction a 3 analyses). Generation : `python3 gen_capere.py NF_1 ... NF_5`.
- **`reverse_capere_complet.pdf`** : les **126 formes uniques**, classees alphabetiquement, questions a completer puis correction en tableau 2 colonnes indiquant **toutes** les analyses possibles des formes ambigues. Generation : `python3 gen_capere.py complet`.
- Saveurs `30_N...` (ind. + subj. + imperatif) et `IS_N...` (ind. + subj. seulement), 30 formes (10 actives / 20 passives) : `python3 gen_capere.py 30_1 30_2 ...` / `IS_1 ...`.

A la racine : `conjugaison_capere_complet.pdf` (tableau complet, genere par `gen_tableau_capere.py` — voir `comment_generer_tableau_conjug_capere.md`).

## Lancement (environnement)

```bash
env -i PATH=/usr/bin:/bin HOME=$HOME LANG=C.UTF-8 \
  /home/hermes/.hermes/hermes-agent/venv/bin/python3 gen_capere.py TF_1 TF_2 TF_3 TF_4 TF_5
```

⚠️ Lancer avec un **environnement propre** (venv Hermes + `env -i`) : sinon un PIL casse herite d'un autre environnement est importe et reportlab echoue (`ImportError: cannot import name '_imaging' from 'PIL'`).

## Prompt a copier dans une nouvelle session Hermes

```
Regenere les fichiers d'exercice de conjugaison latine pour le verbe CAPERE (actif et passif).
Le script de generation est ici :
/home/hermes/nasdcsr/CTR/CI/DCSR/abarenco/default/D2c/hermes/lapo/latin/repetitionsverbes/CAPERE/gen_capere.py

Produire dans le meme repertoire :
- 5 fichiers capere1.pdf a capere5.pdf (exercice direct, 30 questions, 3 pages A4) : argument `direct`
- 5 fichiers reverse_capere_TF_1..5.pdf (serie livree) : arguments `TF_1 TF_2 TF_3 TF_4 TF_5`
- reverse_capere_complet.pdf : argument `complet`
Regles reverse : doublets de 2e sg passif en une seule variante tiree au hasard
(jamais les deux), aucune forme graphique posee deux fois par fiche.
Executez avec l'interpreter du venv Hermes en environnement propre :
env -i PATH=/usr/bin:/bin HOME=$HOME LANG=C.UTF-8 /home/hermes/.hermes/hermes-agent/venv/bin/python3
```

## Temps verbaux couverts

**Indicatif actif** : present, imparfait, parfait, plus-que-parfait, futur simple, futur anterieur
**Subjonctif actif** : present, imparfait, parfait, plus-que-parfait
**Indicatif passif** : les 6 memes temps (parfaits = captus, -a, -um + sum/eram/ero)
**Subjonctif passif** : les 4 memes temps (parfaits = captus, -a, -um + sim/essem)
**Infinitifs** : present actif *capere* (prendre), passe actif *cepisse* (avoir pris), futur actif *capturus, -a, -um esse* ; present passif *capi* (être pris(e)), passe passif *captum esse* (avoir été pris(e)), futur passif *captum iri* (devoir être pris(e))
**Imperatif present** : actif *cape* / *capite* ; passif *capere* / *capimini*
**Participe** : present actif *capiens, capientis* (prenant), futur actif *capturus, -a, -um* ; futur passif/gerondif *capiendus, -a, -um* (devant être pris(e)), parfait passif *captus, -a, -um* (pris(e), ayant été pris(e)).
**Supin** : accusatif *captum* (pour prendre), ablatif *captu* (à être pris(e) (ex. facilis captu)).
**Variante** : 3e pl. parfait actif *ceperunt / cepere* (variante « longue » courante en poesie).

Au total : 136 entrees, **126 formes uniques** (les homographies sans macrons fusionnent).

## Formes ambigues

Le script detecte automatiquement les formes ambigues (ex. *ceperis* = Ind. futur ant. 2e sg / Subj. parfait 2e sg, idem *ceperimus/ceperitis/ceperint*) et les mentionne dans la correction avec toutes les possibilites et leurs traductions.

2e personne du singulier des temps simples du passif : les deux variantes existent (capere = caperis ; capiebare = capiebaris ; capiere = capieris ; capiare = capiaris ; caperere = capereris). Dans les fiches **reverse**, une seule des deux variantes est affichee (tiree au hasard, jamais les deux) ; la variante evitee si elle collerait avec une autre forme de la fiche. Le tableau, lui, affiche les deux.
La forme nue *capere* est triple : Inf. present actif / Imperatif present 2e sg passif / Ind. present passif 2e sg (3 analyses) — sans macrons, tout se confond.

## Verification des formes

Les 20 temps/voix + infinitifs + imperatifs + participes + supins ont ete verifies le **16 nov. 2026** par deux sous-agents independants (un par dictionnaire) : **aucune erreur** sur ~120 formes vérifiées ; le génitif du participe présent est **capientis** (e bref — le macron de « capiēntis » n'existe qu'au nominatif *capiēns*). Piège confirmé : le futur passif 2e sg est **capiere/capieris**, distinct du présent **capere/caperis** (homographe de l'infinitif).
Points confirmes :
    - désinences -io confirmées : **capio, capis, capit, capiunt, capitis** ; imparfait/futur en « -ie- » (capiebam, capiam) ;
    - parfait **cepi** ; 3e pl. **ceperunt** avec variante « longue » **cepere** (cēpēre) ;
    - supins **captum / captu** attestés (type *facilis captu*) ; gérondif **capiendus** (variante rare *capiundus* non retenue) ;
    - présent passif 2e sg **capere** (homographe de l'infinitif actif) ; impératifs passifs **capere / capimini** ;
    - traduction de référence « prendre, saisir » validée (subj. imparfait FR : « que je prisse, qu'il prît »).
Sources :
- **Wiktionnaire anglais**, entree « capio » : https://en.wiktionary.org/wiki/capio#Latin ;
- **Wiktionnaire francophone**, table de conjugaison : https://fr.wiktionary.org/wiki/Conjugaison:latin/capio ;
- corrobore par Cactus2000 (latin.cactus2000.de) et Dicolatin (dicolatin.com).

## Particularités du gabarit

- Séries disponibles : direct/reverse/30/IS/NF/TF/complet, avec fusion des homographies via `_AMBIG`.
- Doublets passifs et variantes de parfait propres au verbe geres par la table `_AMBIG` du script.
- 3e pl. parfait actif stockee en doublet « ceperunt / cepere ».
