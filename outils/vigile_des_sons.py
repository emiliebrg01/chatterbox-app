"""Refuse un commit qui contient un son absent de sons_autorises.txt.

Le dépôt est public : une voix envoyée sur GitHub ne peut plus être reprise.
Limite : un son est reconnu à la fin de son nom. Renommé en .txt ou placé
dans un .zip, il n'est pas vu.
"""

import hashlib
import subprocess
import sys

LISTE = "sons_autorises.txt"

# .pt : Chatterbox peut y enregistrer une voix. Les vidéos ont aussi du son.
FORMATS = (
    ".wav", ".mp3", ".flac", ".m4a", ".aac", ".ogg", ".opus", ".wma", ".aiff",
    ".aif", ".amr", ".3gp", ".mp4", ".mov", ".mkv", ".webm", ".avi", ".pt",
)


def git(*arguments):
    return subprocess.run(["git", *arguments], capture_output=True, check=True).stdout


def fichiers_du_commit():
    """Les fichiers ajoutés ou modifiés, sans ceux qui sont supprimés."""
    noms = git("diff", "--cached", "--name-only", "--no-renames", "--diff-filter=d", "-z")
    return [nom for nom in noms.decode("utf-8").split("\0") if nom]


def contenu_du_commit(nom):
    """Le contenu qui part vraiment dans le commit, pas celui du dossier."""
    return git("show", f":{nom}")


def sons_autorises():
    """Les couples (empreinte, nom) de la liste."""
    if not git("ls-files", "--", LISTE):
        return set()
    lignes = contenu_du_commit(LISTE).decode("utf-8-sig").splitlines()
    couples = (ligne.split(maxsplit=1) for ligne in lignes if not ligne.startswith("#"))
    return {(c[0].lower(), c[1].strip()) for c in couples if len(c) == 2}


def main():
    sys.stderr.reconfigure(encoding="utf-8")
    sons = [nom for nom in fichiers_du_commit() if nom.lower().endswith(FORMATS)]
    if not sons:
        return 0

    autorises = sons_autorises()
    refuses = [
        nom for nom in sons
        if (hashlib.sha256(contenu_du_commit(nom)).hexdigest(), nom) not in autorises
    ]
    if not refuses:
        return 0

    print("COMMIT REFUSÉ : ces sons ne sont pas autorisés.", file=sys.stderr)
    for nom in refuses:
        print(f"  - {nom}", file=sys.stderr)
    print(f"Seuls les sons de {LISTE}, choisis par Emilie, peuvent être publiés.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
