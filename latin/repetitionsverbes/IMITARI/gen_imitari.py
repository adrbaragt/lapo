#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Données de conjugaison — IMITARI (imitor), verbe déponent de la 1re conjugaison.

Module de données pour l'app d'entraînement (build_verbe_app.py) : interface
identique aux gen_<verbe>.py des verbes actifs (CONJUGATIONS, FR_CONJ,
PERSON_NAME, _mode_label, _trad, _full_form_map). Verbe DÉPONENT : désinences
passives à sens actif (temps « composés » = participe + sum).

Formes latines vérifiées le 23 déc. 2026 sur le Wiktionnaire (entrée « imitor »,
en.wiktionary.org + Conjugaison:latin/imitor sur fr.wiktionary.org) — contrôle
automatique jeton par jeton (métagénérateur /tmp/opencode/gen_deponent_tables.py).
Pas de macrons (convention du dépôt).
"""

CONJUGATIONS = {'Ind. Present': {1: ('imitor', 'je'), 2: ('imitare / imitaris', 'tu'), 3: ('imitatur', 'il/elle'), 4: ('imitamur', 'nous'), 5: ('imitamini', 'vous'), 6: ('imitantur', 'ils/elles')}, 'Ind. Imperfait': {1: ('imitabar', 'je'), 2: ('imitabare / imitabaris', 'tu'), 3: ('imitabatur', 'il/elle'), 4: ('imitabamur', 'nous'), 5: ('imitabamini', 'vous'), 6: ('imitabantur', 'ils/elles')}, 'Ind. Futur simple': {1: ('imitabor', 'je'), 2: ('imitabere / imitaberis', 'tu'), 3: ('imitabitur', 'il/elle'), 4: ('imitabimur', 'nous'), 5: ('imitabimini', 'vous'), 6: ('imitabuntur', 'ils/elles')}, 'Subj. Present': {1: ('imiter', 'je'), 2: ('imitere / imiteris', 'tu'), 3: ('imitetur', 'il/elle'), 4: ('imitemur', 'nous'), 5: ('imitemini', 'vous'), 6: ('imitentur', 'ils/elles')}, 'Subj. Imperfait': {1: ('imitarer', 'je'), 2: ('imitarere / imitareris', 'tu'), 3: ('imitaretur', 'il/elle'), 4: ('imitaremur', 'nous'), 5: ('imitaremini', 'vous'), 6: ('imitarentur', 'ils/elles')}, 'Ind. Parfait': {1: ('imitatus sum', 'je'), 2: ('imitatus es', 'tu'), 3: ('imitatus est', 'il/elle'), 4: ('imitati sumus', 'nous'), 5: ('imitati estis', 'vous'), 6: ('imitati sunt', 'ils/elles')}, 'Ind. Plus-que-parfait': {1: ('imitatus eram', 'je'), 2: ('imitatus eras', 'tu'), 3: ('imitatus erat', 'il/elle'), 4: ('imitati eramus', 'nous'), 5: ('imitati eratis', 'vous'), 6: ('imitati erant', 'ils/elles')}, 'Ind. Futur anterieur': {1: ('imitatus ero', 'je'), 2: ('imitatus eris', 'tu'), 3: ('imitatus erit', 'il/elle'), 4: ('imitati erimus', 'nous'), 5: ('imitati eritis', 'vous'), 6: ('imitati erint', 'ils/elles')}, 'Subj. Parfait': {1: ('imitatus sim', 'je'), 2: ('imitatus sis', 'tu'), 3: ('imitatus sit', 'il/elle'), 4: ('imitati simus', 'nous'), 5: ('imitati sitis', 'vous'), 6: ('imitati sint', 'ils/elles')}, 'Subj. Plus-que-parfait': {1: ('imitatus essem', 'je'), 2: ('imitatus esses', 'tu'), 3: ('imitatus esset', 'il/elle'), 4: ('imitati essemus', 'nous'), 5: ('imitati essetis', 'vous'), 6: ('imitati essent', 'ils/elles')}, 'Inf. Present': {0: ('imitari', '—')}, 'Inf. Parfait': {0: ('imitatus, -a, -um esse', '—')}, 'Inf. Futur': {0: ('imitaturus, -a, -um esse', '—')}, 'Imper. Present': {2: ('imitare', 'tu'), 5: ('imitamini', 'vous')}, 'Part. Present': {0: ('imitans', '—')}, 'Part. Futur': {0: ('imitaturus, -a, -um', '—')}, 'Part. Parfait': {0: ('imitatus, -a, -um', '—')}, 'Supin. Accusatif': {0: ('imitatum', '—')}, 'Supin. Ablatif': {0: ('imitatu', '—')}}

FR_CONJ = {'Ind. Present': {1: "j'imite", 2: 'tu imites', 3: 'il/elle imite', 4: 'nous imitons', 5: 'vous imitez', 6: 'ils imitent'}, 'Ind. Imperfait': {1: "j'imitais", 2: 'tu imitais', 3: 'il/elle imitait', 4: 'nous imitions', 5: 'vous imitiez', 6: 'ils imitaient'}, 'Ind. Futur simple': {1: "j'imiterai", 2: 'tu imiteras', 3: 'il/elle imitera', 4: 'nous imiterons', 5: 'vous imiterez', 6: 'ils imiteront'}, 'Subj. Present': {1: "que j'imite", 2: 'que tu imites', 3: "qu'il/elle imite", 4: 'que nous imitions', 5: 'que vous imitiez', 6: "qu'ils imitent"}, 'Subj. Imperfait': {1: "que j'imitasse", 2: 'que tu imitasses', 3: "qu'il/elle imitât", 4: 'que nous imitassions', 5: 'que vous imitassiez', 6: "qu'ils imitassent"}, 'Ind. Parfait': {1: "j'ai imité", 2: 'tu as imité', 3: 'il/elle a imité', 4: 'nous avons imité', 5: 'vous avez imité', 6: 'ils/elles ont imité'}, 'Ind. Plus-que-parfait': {1: "j'avais imité", 2: 'tu avais imité', 3: 'il/elle avait imité', 4: 'nous avions imité', 5: 'vous aviez imité', 6: 'ils/elles avaient imité'}, 'Ind. Futur anterieur': {1: "j'aurai imité", 2: 'tu auras imité', 3: 'il/elle aura imité', 4: 'nous aurons imité', 5: 'vous aurez imité', 6: 'ils/elles auront imité'}, 'Subj. Parfait': {1: "que j'aie imité", 2: 'que tu aies imité', 3: 'que il/elle ait imité', 4: 'que nous ayons imité', 5: 'que vous ayez imité', 6: 'que ils/elles aient imité'}, 'Subj. Plus-que-parfait': {1: "que j'eusse imité", 2: 'que tu esses imité', 3: 'que il/elle eût imité', 4: 'que nous eussions imité', 5: 'que vous eussiez imité', 6: 'que ils/elles eussent imité'}, 'Inf. Present': {0: 'imiter'}, 'Inf. Parfait': {0: 'avoir imité'}, 'Inf. Futur': {0: "être sur le point d'imiter"}, 'Part. Present': {0: 'imitant'}, 'Part. Futur': {0: "sur le point d'imiter, devant imiter"}, 'Part. Parfait': {0: 'ayant imité'}, 'Supin. Accusatif': {0: 'pour imiter (but)'}, 'Supin. Ablatif': {0: 'à imiter'}, 'Imper. Present': {2: 'imite', 5: 'imitez'}}

# Confusions de surface sans macrons : l'impératif 2e sg = variante courte du
# présent (2e sg) — parfois aussi du futur (utor).
_AMBIG = {'imitare': [('Ind. Present', 2)]}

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
