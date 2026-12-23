#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Données de conjugaison — PATI (patior), verbe déponent de la 3e conjugaison mixte (-io).

Module de données pour l'app d'entraînement (build_verbe_app.py) : interface
identique aux gen_<verbe>.py des verbes actifs (CONJUGATIONS, FR_CONJ,
PERSON_NAME, _mode_label, _trad, _full_form_map). Verbe DÉPONENT : désinences
passives à sens actif (temps « composés » = participe + sum).

Formes latines vérifiées le 23 déc. 2026 sur le Wiktionnaire (entrée « patior »,
en.wiktionary.org + Conjugaison:latin/patior sur fr.wiktionary.org) — contrôle
automatique jeton par jeton (métagénérateur /tmp/opencode/gen_deponent_tables.py).
Pas de macrons (convention du dépôt).
"""

CONJUGATIONS = {'Ind. Present': {1: ('patior', 'je'), 2: ('patere / pateris', 'tu'), 3: ('patitur', 'il/elle'), 4: ('patimur', 'nous'), 5: ('patimini', 'vous'), 6: ('patiuntur', 'ils/elles')}, 'Ind. Imperfait': {1: ('patiebar', 'je'), 2: ('patiebare / patiebaris', 'tu'), 3: ('patiebatur', 'il/elle'), 4: ('patiebamur', 'nous'), 5: ('patiebamini', 'vous'), 6: ('patiebantur', 'ils/elles')}, 'Ind. Futur simple': {1: ('patiar', 'je'), 2: ('patiere / patieris', 'tu'), 3: ('patietur', 'il/elle'), 4: ('patiemur', 'nous'), 5: ('patiemini', 'vous'), 6: ('patientur', 'ils/elles')}, 'Subj. Present': {1: ('patiar', 'je'), 2: ('patiare / patiaris', 'tu'), 3: ('patiatur', 'il/elle'), 4: ('patiamur', 'nous'), 5: ('patiamini', 'vous'), 6: ('patiantur', 'ils/elles')}, 'Subj. Imperfait': {1: ('paterer', 'je'), 2: ('paterere / patereris', 'tu'), 3: ('pateretur', 'il/elle'), 4: ('pateremur', 'nous'), 5: ('pateremini', 'vous'), 6: ('paterentur', 'ils/elles')}, 'Ind. Parfait': {1: ('passus sum', 'je'), 2: ('passus es', 'tu'), 3: ('passus est', 'il/elle'), 4: ('passi sumus', 'nous'), 5: ('passi estis', 'vous'), 6: ('passi sunt', 'ils/elles')}, 'Ind. Plus-que-parfait': {1: ('passus eram', 'je'), 2: ('passus eras', 'tu'), 3: ('passus erat', 'il/elle'), 4: ('passi eramus', 'nous'), 5: ('passi eratis', 'vous'), 6: ('passi erant', 'ils/elles')}, 'Ind. Futur anterieur': {1: ('passus ero', 'je'), 2: ('passus eris', 'tu'), 3: ('passus erit', 'il/elle'), 4: ('passi erimus', 'nous'), 5: ('passi eritis', 'vous'), 6: ('passi erint', 'ils/elles')}, 'Subj. Parfait': {1: ('passus sim', 'je'), 2: ('passus sis', 'tu'), 3: ('passus sit', 'il/elle'), 4: ('passi simus', 'nous'), 5: ('passi sitis', 'vous'), 6: ('passi sint', 'ils/elles')}, 'Subj. Plus-que-parfait': {1: ('passus essem', 'je'), 2: ('passus esses', 'tu'), 3: ('passus esset', 'il/elle'), 4: ('passi essemus', 'nous'), 5: ('passi essetis', 'vous'), 6: ('passi essent', 'ils/elles')}, 'Inf. Present': {0: ('pati', '—')}, 'Inf. Parfait': {0: ('passus, -a, -um esse', '—')}, 'Inf. Futur': {0: ('passurus, -a, -um esse', '—')}, 'Imper. Present': {2: ('patere', 'tu'), 5: ('patimini', 'vous')}, 'Part. Present': {0: ('patiens', '—')}, 'Part. Futur': {0: ('passurus, -a, -um', '—')}, 'Part. Parfait': {0: ('passus, -a, -um', '—')}, 'Supin. Accusatif': {0: ('passum', '—')}, 'Supin. Ablatif': {0: ('passu', '—')}}

FR_CONJ = {'Ind. Present': {1: 'je souffre', 2: 'tu souffres', 3: 'il/elle souffre', 4: 'nous souffrons', 5: 'vous souffrez', 6: 'ils souffrent'}, 'Ind. Imperfait': {1: 'je souffrais', 2: 'tu souffrais', 3: 'il/elle souffrait', 4: 'nous souffrions', 5: 'vous souffriez', 6: 'ils souffraient'}, 'Ind. Futur simple': {1: 'je souffrirai', 2: 'tu souffriras', 3: 'il/elle souffrira', 4: 'nous souffrirons', 5: 'vous souffrirez', 6: 'ils souffriront'}, 'Subj. Present': {1: 'que je souffre', 2: 'que tu souffres', 3: "qu'il/elle souffre", 4: 'que nous souffrions', 5: 'que vous souffriez', 6: "qu'ils souffrent"}, 'Subj. Imperfait': {1: 'que je souffrisse', 2: 'que tu souffrisses', 3: "qu'il/elle souffrît", 4: 'que nous souffrissions', 5: 'que vous souffrissiez', 6: "qu'ils souffrissent"}, 'Ind. Parfait': {1: "j'ai souffert", 2: 'tu as souffert', 3: 'il/elle a souffert', 4: 'nous avons souffert', 5: 'vous avez souffert', 6: 'ils/elles ont souffert'}, 'Ind. Plus-que-parfait': {1: "j'avais souffert", 2: 'tu avais souffert', 3: 'il/elle avait souffert', 4: 'nous avions souffert', 5: 'vous aviez souffert', 6: 'ils/elles avaient souffert'}, 'Ind. Futur anterieur': {1: "j'aurai souffert", 2: 'tu auras souffert', 3: 'il/elle aura souffert', 4: 'nous aurons souffert', 5: 'vous aurez souffert', 6: 'ils/elles auront souffert'}, 'Subj. Parfait': {1: "que j'aie souffert", 2: 'que tu aies souffert', 3: 'que il/elle ait souffert', 4: 'que nous ayons souffert', 5: 'que vous ayez souffert', 6: 'que ils/elles aient souffert'}, 'Subj. Plus-que-parfait': {1: "que j'eusse souffert", 2: 'que tu esses souffert', 3: 'que il/elle eût souffert', 4: 'que nous eussions souffert', 5: 'que vous eussiez souffert', 6: 'que ils/elles eussent souffert'}, 'Inf. Present': {0: 'souffrir, endurer'}, 'Inf. Parfait': {0: 'avoir souffert'}, 'Inf. Futur': {0: 'être sur le point de souffrir'}, 'Part. Present': {0: 'souffrant'}, 'Part. Futur': {0: 'sur le point de souffrir, devant souffrir'}, 'Part. Parfait': {0: 'ayant souffert'}, 'Supin. Accusatif': {0: 'pour souffrir (but)'}, 'Supin. Ablatif': {0: 'à supporter'}, 'Imper. Present': {2: 'souffre', 5: 'souffrez'}}

# Confusions de surface sans macrons : l'impératif 2e sg = variante courte du
# présent (2e sg) — parfois aussi du futur (utor).
_AMBIG = {'patere': [('Ind. Present', 2)]}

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
