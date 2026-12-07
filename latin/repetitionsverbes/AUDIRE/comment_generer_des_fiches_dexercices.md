# Comment regénérer les fiches d'exercice AUDIRE

Ce repertoire contient le script `gen_audire.py` qui genere automatiquement des fiches d'exercice de conjugaison latine pour le verbe **AUDIRE** (4e conjugaison, entendre, écouter), **voix active ET voix passive**. Script **autonome** (donnees verifiees le 16 nov. 2026, voir plus bas).

## Sorties

Chaque execution produit dans le repertoire du script (ou le repertoire passe en argument) :

- **5 fichiers classiques** (`audire1.pdf` a `audire5.pdf`) : l'eleve doit conjuguer AUDIRE selon la personne, le temps **et la voix** (les temps passifs portent la mention « passif ») donnes. 30 questions par fiche, 3 pages A4 (questions + lignes a completer + correction en 2 colonnes). Generation : `python3 gen_audire.py direct`.
- **Fichiers inverses** (`reverse_audire1.pdf` ...) : l'eleve voit la forme latine et doit identifier le mode, le temps, **la voix**, la personne et la traduction en francais. 30 questions par fiche, 3 pages A4. Generation : `python3 gen_audire.py reverse`.
- **`reverse_audire_TF_1.pdf` a `reverse_audire_TF_5.pdf`** (serie livree) : tirage au hasard parmi **TOUTES les formes** (indicatif, subjonctif, imperatif, infinitif, participe, supin), 30 questions : **10 actives, 20 passives**, correction exhaustive sur page separee. **Chaque fiche TF contient d'office** l'imperatif actif (*audi* / *audite*) et passif (*audire* / *audimini*) ainsi que les infinitifs present (*audire* actif, *audiri* passif) et parfait (*audivisse* actif, *auditum esse* passif) ; les autres formes sont tirees au hasard. Generation : `python3 gen_audire.py TF_1 TF_2 TF_3 TF_4 TF_5`.
- **`reverse_audire_NF_1..5.pdf`** (non flechis) : imperatif + infinitif + participe + supin, **15 questions = tout le pool (8 actives / 7 passives)** — le passif *audire* (imperatif 2e sg) est graphiquement identique a l'actif *audire* (infinitif) et n'est pose qu'une fois (correction a 3 analyses). Generation : `python3 gen_audire.py NF_1 ... NF_5`.
- **`reverse_audire_complet.pdf`** : les **127 formes uniques**, classees alphabetiquement, questions a completer puis correction en tableau 2 colonnes indiquant **toutes** les analyses possibles des formes ambigues. Generation : `python3 gen_audire.py complet`.
- Saveurs `30_N...` (ind. + subj. + imperatif) et `IS_N...` (ind. + subj. seulement), 30 formes (10 actives / 20 passives) : `python3 gen_audire.py 30_1 30_2 ...` / `IS_1 ...`.

A la racine : `conjugaison_audire_complet.pdf` (tableau complet, genere par `gen_tableau_audire.py` — voir `comment_generer_tableau_conjug_audire.md`).

## Lancement (environnement)

```bash
env -i PATH=/usr/bin:/bin HOME=$HOME LANG=C.UTF-8 \
  /home/hermes/.hermes/hermes-agent/venv/bin/python3 gen_audire.py TF_1 TF_2 TF_3 TF_4 TF_5
```

⚠️ Lancer avec un **environnement propre** (venv Hermes + `env -i`) : sinon un PIL casse herite d'un autre environnement est importe et reportlab echoue (`ImportError: cannot import name '_imaging' from 'PIL'`).

## Prompt a copier dans une nouvelle session Hermes

```
Regenere les fichiers d'exercice de conjugaison latine pour le verbe AUDIRE (actif et passif).
Le script de generation est ici :
/home/hermes/nasdcsr/CTR/CI/DCSR/abarenco/default/D2c/hermes/lapo/latin/repetitionsverbes/AUDIRE/gen_audire.py

Produire dans le meme repertoire :
- 5 fichiers audire1.pdf a audire5.pdf (exercice direct, 30 questions, 3 pages A4) : argument `direct`
- 5 fichiers reverse_audire_TF_1..5.pdf (serie livree) : arguments `TF_1 TF_2 TF_3 TF_4 TF_5`
- reverse_audire_complet.pdf : argument `complet`
Regles reverse : doublets de 2e sg passif en une seule variante tiree au hasard
(jamais les deux), aucune forme graphique posee deux fois par fiche.
Executez avec l'interpreter du venv Hermes en environnement propre :
env -i PATH=/usr/bin:/bin HOME=$HOME LANG=C.UTF-8 /home/hermes/.hermes/hermes-agent/venv/bin/python3
```

## Temps verbaux couverts

**Indicatif actif** : present, imparfait, parfait, plus-que-parfait, futur simple, futur anterieur
**Subjonctif actif** : present, imparfait, parfait, plus-que-parfait
**Indicatif passif** : les 6 memes temps (parfaits = auditus, -a, -um + sum/eram/ero)
**Subjonctif passif** : les 4 memes temps (parfaits = auditus, -a, -um + sim/essem)
**Infinitifs** : present actif *audire* (entendre), passe actif *audivisse* (avoir entendu), futur actif *auditurus, -a, -um esse* ; present passif *audiri* (être entendu(e)), passe passif *auditum esse* (avoir été entendu(e)), futur passif *auditum iri* (devoir être entendu(e))
**Imperatif present** : actif *audi* / *audite* ; passif *audire* / *audimini*
**Participe** : present actif *audiens, audientis* (entendant), futur actif *auditurus, -a, -um* ; futur passif/gerondif *audiendus, -a, -um* (devant être entendu(e)), parfait passif *auditus, -a, -um* (entendu(e), ayant été entendu(e)).
**Supin** : accusatif *auditum* (pour entendre), ablatif *auditu* (à être entendu(e) (ex. iucundus auditu)).
**Variante** : 3e pl. parfait actif *audiverunt / audivere* (variante « longue » courante en poesie).

Au total : 136 entrees, **127 formes uniques** (les homographies sans macrons fusionnent).

## Formes ambigues

Le script detecte automatiquement les formes ambigues (ex. *audiveris* = Ind. futur ant. 2e sg / Subj. parfait 2e sg, idem *audiverimus/audiveritis/audiverint*) et les mentionne dans la correction avec toutes les possibilites et leurs traductions.

2e personne du singulier des temps simples du passif : les deux variantes existent (audire = audiris ; audiebare = audiebaris ; audiere = audieris ; audiare = audiaris ; audirere = audireris). Dans les fiches **reverse**, une seule des deux variantes est affichee (tiree au hasard, jamais les deux) ; la variante evitee si elle collerait avec une autre forme de la fiche. Le tableau, lui, affiche les deux.
La forme nue *audire* est triple : Inf. present actif / Imperatif present 2e sg passif / Ind. present passif 2e sg (3 analyses) — sans macrons, tout se confond.

## Verification des formes

Les 20 temps/voix + infinitifs + imperatifs + participes + supins ont ete verifies le **16 nov. 2026** par deux sous-agents independants (un par dictionnaire) : **aucune erreur** dans la liste soumise (deux agents indépendants d'accord). Le Wiktionnaire francophone affiche une **coquille** à l'imparfait passif (« audēbar ») : la forme correcte est bien **audiebar**, confirmée par Cactus2000 et Dicolatin — conservée telle quelle.
Points confirmes :
    - parfait **audivi** régulier ; 3e pl. **audiverunt** avec variante « longue » **audivere** (audīvēre) ;
    - supins **auditum / auditū** attestés (type *iucundus auditu*) ;
    - subjonctif imparfait **audirem** (4e conj. : audī-re+m) confirmé sur les 6 personnes ;
    - à surveiller sans macrons : **audient** (3e pl. futur indicatif) ≠ **audiant** (3e pl. subjonctif présent) ;
    - formes contractes (audisti, audimus « parfait »...) et variantes poétiques (audiī, audīrunt) non retenues (hors scope scolaire).
Sources :
- **Wiktionnaire anglais**, entree « audio » : https://en.wiktionary.org/wiki/audio#Latin ;
- **Wiktionnaire francophone**, table de conjugaison : https://fr.wiktionary.org/wiki/Conjugaison:latin/audio ;
- corrobore par Cactus2000 (latin.cactus2000.de) et Dicolatin (dicolatin.com).

## Particularités du gabarit

- Séries disponibles : direct/reverse/30/IS/NF/TF/complet, avec fusion des homographies via `_AMBIG`.
- Doublets passifs et variantes de parfait propres au verbe geres par la table `_AMBIG` du script.
- 3e pl. parfait actif stockee en doublet « audiverunt / audivere ».
