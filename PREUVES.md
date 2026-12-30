# Index des preuves

Niveau visé : Outstanding partout, Solid si manque de temps. Au 29/12/2026 : preuves écrites d'Agents C3 réunies, Agents C1 et Web C1 commencées.

| Compétence | À ouvrir | Ce qui manque |
|---|---|---|
| Agents C1, cadrer et découper | `JOURNAL.md`, décision 3 (la demande de départ corrigée par l'entretien) ; `GLOSSARY.md` ; `docs/adr/0001-vraie-application-locale-demonstration-en-ligne.md` ; `JOURNAL.md`, décisions 20 et 32 (décisions de contexte) ; [spécification, issue 1](https://github.com/emiliebrg01/chatterbox-app/issues/1) ; `JOURNAL.md`, décisions 26 à 28, 30, 31 et 33 (ambiguïtés levées) ; [15 tickets, issues 2 à 16](https://github.com/emiliebrg01/chatterbox-app/issues/) ; ticket à montrer : [issue 7](https://github.com/emiliebrg01/chatterbox-app/issues/7), qui bloque [l'issue 14](https://github.com/emiliebrg01/chatterbox-app/issues/14) ; vraie dépendance : [l'issue 6](https://github.com/emiliebrg01/chatterbox-app/issues/6) bloquée par [l'issue 3](https://github.com/emiliebrg01/chatterbox-app/issues/3), raison dans `JOURNAL.md` ; `JOURNAL.md`, décision 29 (ce qui n'a pas été découpé) | Essai d'un ticket en session neuve |
| Agents C2, étendre et contrôler | Blocage des voix : `outils/vigile_des_sons.py`, `.githooks/pre-commit`, `tests/test_vigile_des_sons.py` ; `JOURNAL.md`, décision 35 et le blocage obtenu dans le vrai dépôt (essai provoqué), [pull request 17](https://github.com/emiliebrg01/chatterbox-app/pull/17). Actions interdites à l'agent : `.claude/settings.json`, `outils/garde_agent.py`, `tests/test_garde_agent.py` ; `JOURNAL.md`, décision 36 (faille que j'ai trouvée, blocage réel, limites), [pull request 18](https://github.com/emiliebrg01/chatterbox-app/pull/18). Mon instruction : `.claude/skills/ajouter-un-son-demo/SKILL.md` ; `docs/preuves/agents-c2-essais-instruction.md` (un essai où elle sert, un où elle ne sert pas, en sessions neuves) ; `JOURNAL.md`, décision 37. Défaut observé puis corrigé, avec les deux versions : `JOURNAL.md`, décision 38 | Captures d'écran des blocages et des deux essais |
| Agents C3, diagnostiquer | `docs/diagnostics/001-filigrane-none.md` (bug, commande, fausse piste, cause) ; `tests/test_filigrane.py` ; `requirements.txt` ; `JOURNAL.md`, décision 22 | Savoir l'expliquer à l'oral sans aide |
| Web C1, un chiffre décide | `JOURNAL.md`, décisions 6, 12, 24 et 25 (exigence de 5 minutes, calcul, longueur maximale, et ce que voit l'utilisateur au-delà) ; `mesures/` (scripts et résultats) | Module unique, test avec faux moteur vocal |
| Web C2, pipeline | rien | Contrôles rouges puis verts, règle de fusion, image unique, staging puis production |
| Web C3, erreurs en production | rien | Erreurs avec identité, classement, erreur reportée, correction prouvée, signal trompeur |

## À faire hors du code
- [ ] Déclarer l'adresse du dépôt Chatterbox dans les fiches Web C1, C2 et C3 (sinon OceENS est lu).
- [ ] Envoyer l'auto-évaluation et le plan de preuves des trois fiches avant le 4 janvier, 23:59.
