#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Données de conjugaison — VERERI (vereor), verbe déponent de la 2e conjugaison.

Module de données pour l'app d'entraînement (build_verbe_app.py) : interface
identique aux gen_<verbe>.py des verbes actifs (CONJUGATIONS, FR_CONJ,
PERSON_NAME, _mode_label, _trad, _full_form_map). Verbe DÉPONENT : désinences
passives à sens actif (temps « composés » = participe + sum).

Formes latines vérifiées le 23 déc. 2026 sur le Wiktionnaire (entrée « vereor »,
en.wiktionary.org + Conjugaison:latin/vereor sur fr.wiktionary.org) — contrôle
automatique jeton par jeton (métagénérateur /tmp/opencode/gen_deponent_tables.py).
Pas de macrons (convention du dépôt).
"""

CONJUGATIONS = {'Ind. Present': {1: ('vereor', 'je'), 2: ('verere / vereris', 'tu'), 3: ('veretur', 'il/elle'), 4: ('veremur', 'nous'), 5: ('veremini', 'vous'), 6: ('verentur', 'ils/elles')}, 'Ind. Imperfait': {1: ('verebar', 'je'), 2: ('verebare / verebaris', 'tu'), 3: ('verebatur', 'il/elle'), 4: ('verebamur', 'nous'), 5: ('verebamini', 'vous'), 6: ('verebantur', 'ils/elles')}, 'Ind. Futur simple': {1: ('verebor', 'je'), 2: ('verebere / vereberis', 'tu'), 3: ('verebitur', 'il/elle'), 4: ('verebimur', 'nous'), 5: ('verebimini', 'vous'), 6: ('verebuntur', 'ils/elles')}, 'Subj. Present': {1: ('verear', 'je'), 2: ('vereare / verearis', 'tu'), 3: ('vereatur', 'il/elle'), 4: ('vereamur', 'nous'), 5: ('vereamini', 'vous'), 6: ('vereantur', 'ils/elles')}, 'Subj. Imperfait': {1: ('vererer', 'je'), 2: ('vererere / verereris', 'tu'), 3: ('vereretur', 'il/elle'), 4: ('vereremur', 'nous'), 5: ('vereremini', 'vous'), 6: ('vererentur', 'ils/elles')}, 'Ind. Parfait': {1: ('veritus sum', 'je'), 2: ('veritus es', 'tu'), 3: ('veritus est', 'il/elle'), 4: ('veriti sumus', 'nous'), 5: ('veriti estis', 'vous'), 6: ('veriti sunt', 'ils/elles')}, 'Ind. Plus-que-parfait': {1: ('veritus eram', 'je'), 2: ('veritus eras', 'tu'), 3: ('veritus erat', 'il/elle'), 4: ('veriti eramus', 'nous'), 5: ('veriti eratis', 'vous'), 6: ('veriti erant', 'ils/elles')}, 'Ind. Futur anterieur': {1: ('veritus ero', 'je'), 2: ('veritus eris', 'tu'), 3: ('veritus erit', 'il/elle'), 4: ('veriti erimus', 'nous'), 5: ('veriti eritis', 'vous'), 6: ('veriti erint', 'ils/elles')}, 'Subj. Parfait': {1: ('veritus sim', 'je'), 2: ('veritus sis', 'tu'), 3: ('veritus sit', 'il/elle'), 4: ('veriti simus', 'nous'), 5: ('veriti sitis', 'vous'), 6: ('veriti sint', 'ils/elles')}, 'Subj. Plus-que-parfait': {1: ('veritus essem', 'je'), 2: ('veritus esses', 'tu'), 3: ('veritus esset', 'il/elle'), 4: ('veriti essemus', 'nous'), 5: ('veriti essetis', 'vous'), 6: ('veriti essent', 'ils/elles')}, 'Inf. Present': {0: ('vereri', '—')}, 'Inf. Parfait': {0: ('veritus, -a, -um esse', '—')}, 'Inf. Futur': {0: ('veriturus, -a, -um esse', '—')}, 'Imper. Present': {2: ('verere', 'tu'), 5: ('veremini', 'vous')}, 'Part. Present': {0: ('verens', '—')}, 'Part. Futur': {0: ('veriturus, -a, -um', '—')}, 'Part. Parfait': {0: ('veritus, -a, -um', '—')}, 'Supin. Accusatif': {0: ('veritum', '—')}, 'Supin. Ablatif': {0: ('veritu', '—')}}

FR_CONJ = {'Ind. Present': {1: 'je crains', 2: 'tu crains', 3: 'il/elle craint', 4: 'nous craignons', 5: 'vous craignez', 6: 'ils craignent'}, 'Ind. Imperfait': {1: 'je craignais', 2: 'tu craignais', 3: 'il/elle craignait', 4: 'nous craignions', 5: 'vous craigniez', 6: 'ils craignaient'}, 'Ind. Futur simple': {1: 'je craindrai', 2: 'tu craindras', 3: 'il/elle craindra', 4: 'nous craindrons', 5: 'vous craindrez', 6: 'ils craindront'}, 'Subj. Present': {1: 'que je craigne', 2: 'que tu craignes', 3: "qu'il/elle craigne", 4: 'que nous craignions', 5: 'que vous craigniez', 6: "qu'ils craignent"}, 'Subj. Imperfait': {1: 'que je craignisse', 2: 'que tu craignisses', 3: "qu'il/elle craignît", 4: 'que nous craignissions', 5: 'que vous craignissiez', 6: "qu'ils craignissent"}, 'Ind. Parfait': {1: "j'ai craint", 2: 'tu as craint', 3: 'il/elle a craint', 4: 'nous avons craint', 5: 'vous avez craint', 6: 'ils/elles ont craint'}, 'Ind. Plus-que-parfait': {1: "j'avais craint", 2: 'tu avais craint', 3: 'il/elle avait craint', 4: 'nous avions craint', 5: 'vous aviez craint', 6: 'ils/elles avaient craint'}, 'Ind. Futur anterieur': {1: "j'aurai craint", 2: 'tu auras craint', 3: 'il/elle aura craint', 4: 'nous aurons craint', 5: 'vous aurez craint', 6: 'ils/elles auront craint'}, 'Subj. Parfait': {1: "que j'aie craint", 2: 'que tu aies craint', 3: 'que il/elle ait craint', 4: 'que nous ayons craint', 5: 'que vous ayez craint', 6: 'que ils/elles aient craint'}, 'Subj. Plus-que-parfait': {1: "que j'eusse craint", 2: 'que tu esses craint', 3: 'que il/elle eût craint', 4: 'que nous eussions craint', 5: 'que vous eussiez craint', 6: 'que ils/elles eussent craint'}, 'Inf. Present': {0: 'craindre, révérer'}, 'Inf. Parfait': {0: 'avoir craint'}, 'Inf. Futur': {0: 'être sur le point de craindre'}, 'Part. Present': {0: 'craignant'}, 'Part. Futur': {0: 'sur le point de craindre, devant craindre'}, 'Part. Parfait': {0: 'ayant craint'}, 'Supin. Accusatif': {0: 'pour craindre (but)'}, 'Supin. Ablatif': {0: 'à craindre'}, 'Imper. Present': {2: 'crains', 5: 'craignez'}}

# Confusions de surface sans macrons : l'impératif 2e sg = variante courte du
# présent (2e sg) — parfois aussi du futur (utor).
_AMBIG = {'verere': [('Ind. Present', 2)]}

PERSON_NAME = {0: "—", 1: "1re sg", 2: "2e sg", 3: "3e sg",
               4: "1re pl", 5: "2e pl", 6: "3e pl"}
_PRONOUNS = {0: "—", 1: "je", 2: "tu", 3: "il/elle", 4: "nous", 5: "vous", 6: "ils/elles"}


def _mode_label(tense):
    if tense.startswith("Ind."): return "Ind."
    if tense.startswith("Subj."): return "Subj."
    if tense.startswith("Inf."): return "Inf."
    if tense.startswith("Imper."): return "Impér."
    if tense.startswith("Part."): return "Part."
    if tense.startswith("Supin"): return "Supin"
    return "?"


def _trad(pronoun, tense, person):
    """Build French translation for given tense and person."""
    return FR_CONJ.get(tense, {}).get(person, "?")


def _full_form_map():
    """form_map complet, y compris les confusions de surface sans macrons."""
    form_map = {}
    for tense, persons in CONJUGATIONS.items():
        for person, (form, pron) in persons.items():
            form_map.setdefault(form, []).append((tense, person, pron))
    for form, extra in _AMBIG.items():
        for t, p in extra:
            if (t, p, _PRONOUNS[p]) not in form_map.get(form, []):
                form_map.setdefault(form, []).append((t, p, _PRONOUNS[p]))
    return form_map


if __name__ == "__main__":
    fm = _full_form_map()
    amb = {f: len(o) for f, o in fm.items() if len(o) > 1}
    print("  Forms total:", len(fm), " (ambigues:", len(amb), ")")
    for f, n in sorted(amb.items()):
        print("    ", f, "->", n, "analyses")
