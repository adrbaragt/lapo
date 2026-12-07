# Comment regénérer les fiches d'exercice AMARE

Ce repertoire contient le script `gen_amare.py` qui genere automatiquement des fiches d'exercice de conjugaison latine pour le verbe **AMARE**, **voix active ET voix passive**.

## Sorties

Chaque execution produit dans le repertoire du script (ou le repertoire passe en argument) :

- **5 fichiers classiques** (`amare1.pdf` a `amare5.pdf`) : l'eleve doit conjuguer AMARE selon la personne, le temps **et la voix** (les temps passifs portent la mention « passif ») donnes. 30 questions par fiche, 3 pages A4 (questions + lignes a completer + correction en 2 colonnes).
- **8 fichiers inverses** (`reverse_amare1.pdf` a `reverse_amare8.pdf`) : l'eleve voit la forme latine et doit identifier le mode, le temps, **la voix**, la personne et la traduction en francais. 30 questions par fiche, 3 pages A4 (questions avec champs a completer + correction avec formes ambigues indiquees).
- **`reverse_amare_30_1.pdf` a `reverse_amare_30_5.pdf`** (deux saveurs, MEME nom de sortie) :
  - `python3 gen_amare.py 30_1 30_2 30_3 30_4 30_5` : indicatif + subjonctif + **imperatif**.
  - `python3 gen_amare.py IS_1 IS_2 IS_3 IS_4 IS_5` : indicatif + subjonctif **seulement**.
  30 formes tirees au hasard (**10 actives + 20 passives**, melangees), 2 pages de questions + **correction exhaustive sur une page A4 separee** (tirage different a chaque execution). **Les PDF `reverse_amare_30_1–5.pdf` actuellement presents sont la version IS (ind+subj)**. Noms de fichiers partages : lancer une saveur efface l'autre.
- **`reverse_amare_TF_1.pdf` a `reverse_amare_TF_5.pdf`** (toutes formes) : tirage au hasard parmi **TOUTES les formes** (indicatif, subjonctif, imperatif, infinitif, participe, supin — formes non flechies incluses), 30 questions : **10 actives, 20 passives** (1/3 - 2/3), corrigees separees. Generation : `python3 gen_amare.py TF_1 TF_2 TF_3 TF_4 TF_5`.
- **`reverse_amare_NF_1.pdf` a `reverse_amare_NF_5.pdf`** (non flechis) : imperatif + infinitif + participe + supin uniquement, **15 questions = tout le pool (8 actives / 7 passives)** melangees — le passif *amare* (imperatif 2e sg) est graphiquement identique a l'actif *amare* (infinitif) et n'est pose qu'une fois (correction a 4 analyses), 1 page de questions + correction exhaustive sur la page 2. Generation : `python3 gen_amare.py NF_1 NF_2 NF_3 NF_4 NF_5`.
- **1 fiche inverse complete** (`reverse_amare_complet.pdf`) : les **129 formes uniques**, classees alphabetiquement, questions a completer (mode/temps/voix/personne/traduction) puis correction en tableau 2 colonnes indiquant **toutes** les analyses possibles des formes ambigues (ex. *amare* = infinitif present actif, imperatif present passif 2e sg, indicatif present passif 2e sg, subjonctif present passif 2e sg). Generation : `python3 gen_amare.py complet`. Les series 1-8 restent un tirage aleatoire de 30 formes.

## Fichiers additionnels (non regenere's par ce script)

Les series anciennes sont archivees dans le sous-repertoire `OldDocs/` :
- `reverse_amare9.pdf`, `reverse_amare10.pdf`, `reverse_amare_mix1–3.pdf` : series inverses supplementaires generees ponctuellement. **Contenu actif uniquement** a ce jour — les relancer via le script si on les veut avec le passif.
- `reverse_amare_nonfinite1–3.pdf` : formes non flechies (infinitifs, participes, gerondifs, supins) — actives uniquement. Remplacees en pratique par la serie NF (actif+passif).
- `amare1–5.pdf`, `reverse_amare1–8.pdf` (anciennes generations), `conjugaison-6.pdf`.

Hors OldDocs, a la racine : `conjugaison_amare_complet.pdf` (tableau complet, genere par `gen_tableau_amare.py` — voir `comment_generer_tableau_conjug_amare.md`).

## Prompt a copier dans une nouvelle session Hermes

```
Regenere les fichiers d'exercice de conjugaison latine pour le verbe AMARE (actif et passif).
Le script de generation est ici :
/home/hermes/nasdcsr/CTR/CI/DCSR/abarenco/default/D2c/hermes/lapo/latin/repetitionsverbes/AMARE/gen_amare.py

Il doit produire dans le meme repertoire (sans argument) :
- 5 fichiers amare1.pdf a amare5.pdf (exercice direct : conjuguer le verbe, 30 questions, 3 pages A4)
- 8 fichiers reverse_amare1.pdf a reverse_amare8.pdf (exercice inverse : reconnaitre la forme, 30 questions, 3 pages A4)
Avec arguments (voir section Sorties) : `complet` | `30_N...` | `IS_N...` | `NF_N...` | `TF_N...`.
Regles reverse : doublets de 2e sg passif en une seule variante tiree au hasard
(jamais les deux), aucune forme graphique posee deux fois par fiche.

Si reportlab n'est pas installe, installez-le d'abord.
Executez le script avec l'interpreter Python du venv Hermes :
/home/hermes/.hermes/hermes-agent/venv/bin/python3
(lancer avec un environnement propre, env minimal {PATH, HOME, LANG} : sinon un PIL
 casse d'un autre environnement est importe et reportlab echoue au chargement)
```

## Temps verbaux couverts

**Indicatif actif** : present, imparfait, parfait, plus-que-parfait, futur simple, futur anterieur
**Subjonctif actif** : present, imparfait, parfait, plus-que-parfait
**Indicatif passif** : les 6 memes temps
**Subjonctif passif** : les 4 memes temps
**Infinitif** : present actif *amare* (aimer), passe actif *amavisse* (avoir aime),
futur actif *amaturum esse* (devoir aimer) ; present passif *amari* (etre aime(e)),
passe passif *amatum esse* (avoir ete aime(e)), futur passif *amatum iri* (devoir etre aime(e))
**Imperatif present** : actif *ama* / *amate* ; passif *amare* / *amamini*
**Participe** : present actif *amans* (aimant), futur actif *amaturus, -a, -um*
(sur le point d'aimer) ; futur passif/gérondif *amandus, -a, -um* (devant etre aime(e)),
parfait passif *amatus, -a, -um* (aime(e), ayant ete aime(e)).
(Pas de participe present passif ni parfait actif pour un verbe non déponent.)
**Supin** : accusatif *amatum* (pour aimer, but), ablatif *amatu* (a etre aime(e),
ex. dignus amatu).

Au total : 20 temps x 6 personnes = 120 entrees + 16 formes non personnelles
(4 imperatifs, 6 infinitifs, 4 participes, 2 supins) = 136 entrees, 129 formes uniques.
Les questions d'infinitif apparaissent « forme non flechie » (pas de personne).

## Forms ambigues

Le script detecte automatiquement les formes ambigues (ex. *amaveris* = Ind. futur ant. 2e sg / Subj. parfait 2e sg) et les mentionne dans la correction avec les deux possibilites et leurs traductions respectives.

2e personne du singulier des temps simples du passif : les deux variantes existent (*amare / amaris*, *amabere / amaberis*, *amarere / amareris*). Dans les fiches **reverse**, une seule des deux variantes est affichee (tiree au hasard, jamais les deux) — la variante evitee si elle collerait avec une autre forme de la meme fiche (ex. *amare* deja pose comme infinitif). Les fiches normales (correction) peuvent montrer les deux.
De meme, un tirage reverse ne pose jamais deux fois la meme forme graphique (le pool passif est filtre contre le tirage actif).
La forme nue *amare* est quadruple : Inf. present actif (aimer) / Impér. présent 2e sg passif (sois aimé) / Ind. présent passif 2e sg (tu es aimé) / Subj. présent passif 2e sg (que tu sois aimé) — sans macrons, toutes se confondent ; *amamini* est double (Ind. présent passif 2e pl / Impér. présent passif 2e pl).
Parfaits passifs : participe + *sum/eram/ero/sim/essem*, accord *-us/-a/-um* (/-i/-ae/-a au pluriel).
Formes verifiees sur le Wiktionnaire latin (entree « amo », en.wiktionary.org).
