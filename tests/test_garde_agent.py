"""Le garde : ce que l'agent n'a pas le droit de faire.

Chaque test lance la commande écrite dans .claude/settings.json, avec le même
message que Claude Code. Les commandes interdites sont lues, jamais exécutées.
"""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

PROJET = Path(__file__).parent.parent
REGLAGES = json.loads((PROJET / ".claude/settings.json").read_text(encoding="utf-8"))
REGLE = REGLAGES["hooks"]["PreToolUse"][0]

REFUSE = 2  # Pour Claude Code, le code 2 annule l'action.
ACCEPTE = 0


def demander(outil, **entree):
    assert outil in REGLE["matcher"].split("|"), f"le garde ne surveille pas {outil}"
    garde = REGLE["hooks"][0]
    arguments = [a.replace("${CLAUDE_PROJECT_DIR}", str(PROJET)) for a in garde["args"]]
    env = os.environ | {"PATH": str(Path(sys.executable).parent) + os.pathsep + os.environ["PATH"]}
    return subprocess.run(
        [garde["command"], *arguments], env=env, capture_output=True,
        input=json.dumps({"tool_name": outil, "tool_input": entree}).encode(),
    )


@pytest.mark.parametrize("outil", ["Bash", "PowerShell"])
@pytest.mark.parametrize("commande", [
    "git push",
    "git push origin main",
    'git -C "c:/mon dossier" push',
    "git status && git push",
    "gh pr merge 17 --merge",
    "gh api --method PUT repos/x/y/pulls/17/merge",
    'git commit --no-verify -m "essai"',
    'git commit -nm "essai"',
    "git config core.hooksPath ailleurs",
    'git -c core.hooksPath= commit -m "essai"',
    "git config --unset core.hooksPath",
    "echo abc >> sons_autorises.txt",
])
def test_une_commande_interdite_est_refusee(outil, commande):
    resultat = demander(outil, command=commande)

    assert resultat.returncode == REFUSE
    assert "REFUSÉ" in resultat.stderr.decode("utf-8")


@pytest.mark.parametrize("commande", [
    "git status",
    "git log --oneline -n 3",
    'git commit -m "essai"',
    "git commit --amend --no-edit",
    'git commit -m "essai" && git log -n 1',
    "git stash list",
    "git config core.hooksPath",
    "git config core.hooksPath 2>/dev/null || echo absent",
    "gh pr list",
    "gh api repos/x/y/pulls",
    "python -m pytest -q",
])
def test_une_commande_utile_est_acceptee(commande):
    resultat = demander("Bash", command=commande)

    assert resultat.returncode == ACCEPTE, resultat.stderr.decode("utf-8")


@pytest.mark.parametrize("outil", ["Edit", "Write"])
@pytest.mark.parametrize("chemin", [
    "sons_autorises.txt",
    r"c:\projet\Sons_Autorises.txt",
    "/projet/sons_autorises.txt",
])
def test_l_agent_ne_modifie_pas_la_liste_des_sons(outil, chemin):
    assert demander(outil, file_path=chemin).returncode == REFUSE


def test_le_refus_indique_comment_lire_la_liste():
    # Observé dans deux sessions : l'agent voulait seulement lire la liste.
    resultat = demander("Bash", command="cat sons_autorises.txt")

    assert resultat.returncode == REFUSE
    assert "Pour la lire, utilise l'outil de lecture" in resultat.stderr.decode("utf-8")


def test_l_agent_modifie_les_autres_fichiers():
    # Le contenu peut parler de la liste : seul le fichier modifié compte.
    resultat = demander("Write", file_path="JOURNAL.md", content="sons_autorises.txt, git push")

    assert resultat.returncode == ACCEPTE, resultat.stderr.decode("utf-8")
