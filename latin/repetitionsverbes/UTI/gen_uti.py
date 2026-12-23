#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Données de conjugaison — UTI (utor), verbe déponent de la 3e conjugaison.

Module de données pour l'app d'entraînement (build_verbe_app.py) : interface
identique aux gen_<verbe>.py des verbes actifs (CONJUGATIONS, FR_CONJ,
PERSON_NAME, _mode_label, _trad, _full_form_map). Verbe DÉPONENT : désinences
passives à sens actif (temps « composés » = participe + sum).

Formes latines vérifiées le 23 déc. 2026 sur le Wiktionnaire (entrée « utor »,
en.wiktionary.org + Conjugaison:latin/utor sur fr.wiktionary.org) — contrôle
automatique jeton par jeton (métagénérateur /tmp/opencode/gen_deponent_tables.py).
Pas de macrons (convention du dépôt).
"""

CONJUGATIONS = {'Ind. Present': {1: ('utor', 'je'), 2: ('utere / uteris', 'tu'), 3: ('utitur', 'il/elle'), 4: ('utimur', 'nous'), 5: ('utimini', 'vous'), 6: ('utuntur', 'ils/elles')}, 'Ind. Imperfait': {1: ('utebar', 'je'), 2: ('utebare / utebaris', 'tu'), 3: ('utebatur', 'il/elle'), 4: ('utebamur', 'nous'), 5: ('utebamini', 'vous'), 6: ('utebantur', 'ils/elles')}, 'Ind. Futur simple': {1: ('utar', 'je'), 2: ('utere / uteris', 'tu'), 3: ('utetur', 'il/elle'), 4: ('utemur', 'nous'), 5: ('utemini', 'vous'), 6: ('utentur', 'ils/elles')}, 'Subj. Present': {1: ('utar', 'je'), 2: ('utare / utaris', 'tu'), 3: ('utatur', 'il/elle'), 4: ('utamur', 'nous'), 5: ('utamini', 'vous'), 6: ('utantur', 'ils/elles')}, 'Subj. Imperfait': {1: ('uterer', 'je'), 2: ('uterere / utereris', 'tu'), 3: ('uteretur', 'il/elle'), 4: ('uteremur', 'nous'), 5: ('uteremini', 'vous'), 6: ('uterentur', 'ils/elles')}, 'Ind. Parfait': {1: ('usus sum', 'je'), 2: ('usus es', 'tu'), 3: ('usus est', 'il/elle'), 4: ('usi sumus', 'nous'), 5: ('usi estis', 'vous'), 6: ('usi sunt', 'ils/elles')}, 'Ind. Plus-que-parfait': {1: ('usus eram', 'je'), 2: ('usus eras', 'tu'), 3: ('usus erat', 'il/elle'), 4: ('usi eramus', 'nous'), 5: ('usi eratis', 'vous'), 6: ('usi erant', 'ils/elles')}, 'Ind. Futur anterieur': {1: ('usus ero', 'je'), 2: ('usus eris', 'tu'), 3: ('usus erit', 'il/elle'), 4: ('usi erimus', 'nous'), 5: ('usi eritis', 'vous'), 6: ('usi erint', 'ils/elles')}, 'Subj. Parfait': {1: ('usus sim', 'je'), 2: ('usus sis', 'tu'), 3: ('usus sit', 'il/elle'), 4: ('usi simus', 'nous'), 5: ('usi sitis', 'vous'), 6: ('usi sint', 'ils/elles')}, 'Subj. Plus-que-parfait': {1: ('usus essem', 'je'), 2: ('usus esses', 'tu'), 3: ('usus esset', 'il/elle'), 4: ('usi essemus', 'nous'), 5: ('usi essetis', 'vous'), 6: ('usi essent', 'ils/elles')}, 'Inf. Present': {0: ('uti', '—')}, 'Inf. Parfait': {0: ('usus, -a, -um esse', '—')}, 'Inf. Futur': {0: ('usurus, -a, -um esse', '—')}, 'Imper. Present': {2: ('utere', 'tu'), 5: ('utimini', 'vous')}, 'Part. Present': {0: ('utens', '—')}, 'Part. Futur': {0: ('usurus, -a, -um', '—')}, 'Part. Parfait': {0: ('usus, -a, -um', '—')}, 'Supin. Accusatif': {0: ('usum', '—')}, 'Supin. Ablatif': {0: ('usu', '—')}}

FR_CONJ = {'Ind. Present': {1: 'je me sers', 2: 'tu te sers', 3: 'il/elle se sert', 4: 'nous nous servons', 5: 'vous vous servez', 6: 'ils se servent'}, 'Ind. Imperfait': {1: 'je me servais', 2: 'tu te servais', 3: 'il/elle se servait', 4: 'nous nous servions', 5: 'vous vous serviez', 6: 'ils se servaient'}, 'Ind. Futur simple': {1: 'je me servirai', 2: 'tu te serviras', 3: 'il/elle se servira', 4: 'nous nous servirons', 5: 'vous vous servirez', 6: 'ils se serviront'}, 'Subj. Present': {1: 'que je me serve', 2: 'que tu te serves', 3: "qu'il/elle se serve", 4: 'que nous nous servions', 5: 'que vous vous serviez', 6: "qu'ils se servent"}, 'Subj. Imperfait': {1: 'que je me servisse', 2: 'que tu te servisses', 3: "qu'il/elle se servît", 4: 'que nous nous servissions', 5: 'que vous vous servissiez', 6: "qu'ils se servissent"}, 'Ind. Parfait': {1: 'je me suis servi', 2: "tu t'es servi", 3: "il/elle s'est servi", 4: 'nous nous sommes servis', 5: 'vous vous êtes servis', 6: 'ils se sont servis'}, 'Ind. Plus-que-parfait': {1: "je m'étais servi", 2: "tu t'étais servi", 3: "il/elle s'était servi", 4: 'nous nous étions servis', 5: 'vous vous étiez servis', 6: "ils s'étaient servis"}, 'Ind. Futur anterieur': {1: 'je me serai servi', 2: 'tu te seras servi', 3: 'il/elle se sera servi', 4: 'nous nous serons servis', 5: 'vous vous serez servis', 6: 'ils se seront servis'}, 'Subj. Parfait': {1: 'que je me sois servi', 2: 'que tu te sois servi', 3: "qu'il/elle se soit servi", 4: 'que nous nous soyons servis', 5: 'que vous vous soyez servis', 6: "qu'ils se soient servis"}, 'Subj. Plus-que-parfait': {1: 'que je me fusse servi', 2: 'que tu te fusses servi', 3: "qu'il/elle se fût servi", 4: 'que nous nous fussions servis', 5: 'que vous vous fussiez servis', 6: "qu'ils se fussent servis"}, 'Inf. Present': {0: 'user de, se servir de'}, 'Inf. Parfait': {0: "s'être servi"}, 'Inf. Futur': {0: 'être sur le point de se servir'}, 'Part. Present': {0: 'se servant'}, 'Part. Futur': {0: 'sur le point de se servir, devant user'}, 'Part. Parfait': {0: 'ayant usé'}, 'Supin. Accusatif': {0: 'pour user (but)'}, 'Supin. Ablatif': {0: "par l'usage"}, 'Imper. Present': {2: 'sers-toi', 5: 'servez-vous'}}

# Confusions de surface sans macrons : l'impératif 2e sg = variante courte du
# présent (2e sg) — parfois aussi du futur (utor).
_AMBIG = {'utere': [('Ind. Present', 2), ('Ind. Futur simple', 2)]}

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
