#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Données de conjugaison — BLANDIRI (blandior), verbe déponent de la 3e conjugaison mixte (-io).

Module de données pour l'app d'entraînement (build_verbe_app.py) : interface
identique aux gen_<verbe>.py des verbes actifs (CONJUGATIONS, FR_CONJ,
PERSON_NAME, _mode_label, _trad, _full_form_map). Verbe DÉPONENT : désinences
passives à sens actif (temps « composés » = participe + sum).

Formes latines vérifiées le 23 déc. 2026 sur le Wiktionnaire (entrée « blandior »,
en.wiktionary.org + Conjugaison:latin/blandior sur fr.wiktionary.org) — contrôle
automatique jeton par jeton (métagénérateur /tmp/opencode/gen_deponent_tables.py).
Pas de macrons (convention du dépôt).
"""

CONJUGATIONS = {'Ind. Present': {1: ('blandior', 'je'), 2: ('blandire / blandiris', 'tu'), 3: ('blanditur', 'il/elle'), 4: ('blandimur', 'nous'), 5: ('blandimini', 'vous'), 6: ('blandiuntur', 'ils/elles')}, 'Ind. Imperfait': {1: ('blandiebar', 'je'), 2: ('blandiebare / blandiebaris', 'tu'), 3: ('blandiebatur', 'il/elle'), 4: ('blandiebamur', 'nous'), 5: ('blandiebamini', 'vous'), 6: ('blandiebantur', 'ils/elles')}, 'Ind. Futur simple': {1: ('blandiar', 'je'), 2: ('blandiere / blandieris', 'tu'), 3: ('blandietur', 'il/elle'), 4: ('blandiemur', 'nous'), 5: ('blandiemini', 'vous'), 6: ('blandientur', 'ils/elles')}, 'Subj. Present': {1: ('blandiar', 'je'), 2: ('blandiare / blandiaris', 'tu'), 3: ('blandiatur', 'il/elle'), 4: ('blandiamur', 'nous'), 5: ('blandiamini', 'vous'), 6: ('blandiantur', 'ils/elles')}, 'Subj. Imperfait': {1: ('blandirer', 'je'), 2: ('blandirere / blandireris', 'tu'), 3: ('blandiretur', 'il/elle'), 4: ('blandiremur', 'nous'), 5: ('blandiremini', 'vous'), 6: ('blandirentur', 'ils/elles')}, 'Ind. Parfait': {1: ('blanditus sum', 'je'), 2: ('blanditus es', 'tu'), 3: ('blanditus est', 'il/elle'), 4: ('blanditi sumus', 'nous'), 5: ('blanditi estis', 'vous'), 6: ('blanditi sunt', 'ils/elles')}, 'Ind. Plus-que-parfait': {1: ('blanditus eram', 'je'), 2: ('blanditus eras', 'tu'), 3: ('blanditus erat', 'il/elle'), 4: ('blanditi eramus', 'nous'), 5: ('blanditi eratis', 'vous'), 6: ('blanditi erant', 'ils/elles')}, 'Ind. Futur anterieur': {1: ('blanditus ero', 'je'), 2: ('blanditus eris', 'tu'), 3: ('blanditus erit', 'il/elle'), 4: ('blanditi erimus', 'nous'), 5: ('blanditi eritis', 'vous'), 6: ('blanditi erint', 'ils/elles')}, 'Subj. Parfait': {1: ('blanditus sim', 'je'), 2: ('blanditus sis', 'tu'), 3: ('blanditus sit', 'il/elle'), 4: ('blanditi simus', 'nous'), 5: ('blanditi sitis', 'vous'), 6: ('blanditi sint', 'ils/elles')}, 'Subj. Plus-que-parfait': {1: ('blanditus essem', 'je'), 2: ('blanditus esses', 'tu'), 3: ('blanditus esset', 'il/elle'), 4: ('blanditi essemus', 'nous'), 5: ('blanditi essetis', 'vous'), 6: ('blanditi essent', 'ils/elles')}, 'Inf. Present': {0: ('blandiri', '—')}, 'Inf. Parfait': {0: ('blanditus, -a, -um esse', '—')}, 'Inf. Futur': {0: ('blanditurus, -a, -um esse', '—')}, 'Imper. Present': {2: ('blandire', 'tu'), 5: ('blandimini', 'vous')}, 'Part. Present': {0: ('blandiens', '—')}, 'Part. Futur': {0: ('blanditurus, -a, -um', '—')}, 'Part. Parfait': {0: ('blanditus, -a, -um', '—')}, 'Supin. Accusatif': {0: ('blanditum', '—')}, 'Supin. Ablatif': {0: ('blanditu', '—')}}

FR_CONJ = {'Ind. Present': {1: 'je flatte', 2: 'tu flattes', 3: 'il/elle flatte', 4: 'nous flattons', 5: 'vous flattez', 6: 'ils flattent'}, 'Ind. Imperfait': {1: 'je flattais', 2: 'tu flattais', 3: 'il/elle flattait', 4: 'nous flattions', 5: 'vous flattiez', 6: 'ils flattaient'}, 'Ind. Futur simple': {1: 'je flatterai', 2: 'tu flatteras', 3: 'il/elle flattera', 4: 'nous flatterons', 5: 'vous flatterez', 6: 'ils flatteront'}, 'Subj. Present': {1: 'que je flatte', 2: 'que tu flattes', 3: "qu'il/elle flatte", 4: 'que nous flattions', 5: 'que vous flattiez', 6: "qu'ils flattent"}, 'Subj. Imperfait': {1: 'que je flattasse', 2: 'que tu flattasses', 3: "qu'il/elle flattât", 4: 'que nous flattassions', 5: 'que vous flattassiez', 6: "qu'ils flattassent"}, 'Ind. Parfait': {1: "j'ai flatté", 2: 'tu as flatté', 3: 'il/elle a flatté', 4: 'nous avons flatté', 5: 'vous avez flatté', 6: 'ils/elles ont flatté'}, 'Ind. Plus-que-parfait': {1: "j'avais flatté", 2: 'tu avais flatté', 3: 'il/elle avait flatté', 4: 'nous avions flatté', 5: 'vous aviez flatté', 6: 'ils/elles avaient flatté'}, 'Ind. Futur anterieur': {1: "j'aurai flatté", 2: 'tu auras flatté', 3: 'il/elle aura flatté', 4: 'nous aurons flatté', 5: 'vous aurez flatté', 6: 'ils/elles auront flatté'}, 'Subj. Parfait': {1: "que j'aie flatté", 2: 'que tu aies flatté', 3: 'que il/elle ait flatté', 4: 'que nous ayons flatté', 5: 'que vous ayez flatté', 6: 'que ils/elles aient flatté'}, 'Subj. Plus-que-parfait': {1: "que j'eusse flatté", 2: 'que tu esses flatté', 3: 'que il/elle eût flatté', 4: 'que nous eussions flatté', 5: 'que vous eussiez flatté', 6: 'que ils/elles eussent flatté'}, 'Inf. Present': {0: 'flatter, caresser'}, 'Inf. Parfait': {0: 'avoir flatté'}, 'Inf. Futur': {0: 'être sur le point de flatter'}, 'Part. Present': {0: 'flattant'}, 'Part. Futur': {0: 'sur le point de flatter, devant flatter'}, 'Part. Parfait': {0: 'ayant flatté'}, 'Supin. Accusatif': {0: 'pour flatter (but)'}, 'Supin. Ablatif': {0: 'à flatter'}, 'Imper. Present': {2: 'flatte', 5: 'flattez'}}

# Confusions de surface sans macrons : l'impératif 2e sg = variante courte du
# présent (2e sg) — parfois aussi du futur (utor).
_AMBIG = {'blandire': [('Ind. Present', 2)]}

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
