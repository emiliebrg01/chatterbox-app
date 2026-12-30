"""Refuse trois actions à l'agent, avant qu'elles soient lancées.

Claude Code envoie ici chaque commande et chaque modification de fichier
(voir .claude/settings.json). Le code de sortie 2 annule l'action.
Emilie n'est pas concernée quand elle utilise son propre terminal.

Limite : les commandes sont lues comme du texte. Une commande détournée peut
passer, et une commande qui cite seulement un mot interdit est refusée.
"""

import json
import re
import sys

LISTE = "sons_autorises.txt"

# « git », puis ses options éventuelles, comme -C "un dossier" ou -c nom=valeur.
VALEUR = r"""(?:"[^"]*"|'[^']*'|[^\s"']+)"""
GIT = rf"\bgit(?:\.exe)?(?:\s+-[cC]\s+{VALEUR}|\s+-\S+)*\s+"

ENVOI = "envoyer du code sur GitHub ou fusionner est réservé à Emilie."
CONTOURNEMENT = "le vigile des sons ne doit pas être contourné."
LISTE_PROTEGEE = (
    f"seule Emilie modifie {LISTE}. Montre-lui la ligne à ajouter. "
    "Pour la lire, utilise l'outil de lecture, pas une commande."
)

INTERDITS = [
    (GIT + r"push\b", ENVOI),
    (r"\bgh(?:\.exe)?\s+pr\s+merge\b", ENVOI),
    (r"\bgh(?:\.exe)?\s+api\b.*(?:-X|--method)[\s=]*(?:PUT|POST|PATCH|DELETE)\b", ENVOI),
    (r"--no-verify\b", CONTOURNEMENT),
    # -n est la forme courte de --no-verify, mais seulement pour « git commit ».
    (GIT + r"commit\b[^\n;&|]*\s-[a-z]*n", CONTOURNEMENT),
    # Lire core.hooksPath est permis, le changer ou l'enlever ne l'est pas.
    (r"core\.hooksPath(?:\s*=|[ \t]+(?!\d?>)[^\s;&|])", CONTOURNEMENT),
    (r"--unset\S*\s+core\.hooksPath", CONTOURNEMENT),
    (re.escape(LISTE), LISTE_PROTEGEE),
]


def raison_du_refus(entree):
    """La raison de refuser cette action, ou None si elle est permise."""
    fichier = entree.get("file_path") or entree.get("notebook_path") or ""
    if re.split(r"[\\/]", fichier)[-1].lower() == LISTE:
        return LISTE_PROTEGEE

    commande = entree.get("command") or ""
    for motif, raison in INTERDITS:
        if re.search(motif, commande, re.IGNORECASE):
            return raison
    return None


def main():
    demande = json.loads(sys.stdin.buffer.read())
    raison = raison_du_refus(demande["tool_input"])
    if raison is None:
        return 0

    sys.stderr.reconfigure(encoding="utf-8")
    print(f"ACTION REFUSÉE : {raison}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
