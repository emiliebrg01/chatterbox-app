"""Le vigile : aucun son non autorisé ne peut entrer dans un commit.

Chaque test fait de vrais commits, dans un dépôt Git temporaire et vide.
Les faux sons contiennent du texte : aucune vraie voix n'est utilisée.
"""

import hashlib
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

PROJET = Path(__file__).parent.parent
SON = b"faux son choisi pour la demonstration"


class Depot:
    def __init__(self, dossier):
        self.dossier = dossier
        # Sans les variables GIT_, un test ne peut pas toucher le vrai dépôt.
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env["PATH"] = str(Path(sys.executable).parent) + os.pathsep + self.env["PATH"]
        self.git("init", "-q")
        for cle, valeur in {
            "user.name": "Test",
            "user.email": "test@example.invalid",
            "core.hooksPath": ".githooks",
        }.items():
            self.git("config", cle, valeur)

    def git(self, *arguments):
        return subprocess.run(
            ["git", *arguments], cwd=self.dossier, env=self.env,
            capture_output=True, text=True, encoding="utf-8",
        )

    def commit(self, fichiers):
        for nom, contenu in fichiers.items():
            chemin = self.dossier / nom
            chemin.parent.mkdir(parents=True, exist_ok=True)
            chemin.write_bytes(contenu)
            # --force : comme quelqu'un qui contourne .gitignore.
            self.git("add", "--force", nom)
        return self.git("commit", "-m", "essai")


def autoriser(nom, contenu):
    return f"{hashlib.sha256(contenu).hexdigest()}  {nom}\n".encode()


@pytest.fixture
def depot(tmp_path):
    for dossier in (".githooks", "outils"):
        shutil.copytree(PROJET / dossier, tmp_path / dossier)
    return Depot(tmp_path)


@pytest.mark.parametrize("nom", ["voix.wav", "voix.m4a", "dossier/Ma Voix été.MP3"])
def test_un_son_absent_de_la_liste_est_refuse(depot, nom):
    resultat = depot.commit({nom: SON})

    assert resultat.returncode != 0
    assert nom in resultat.stderr


def test_un_son_de_la_liste_est_accepte(depot):
    resultat = depot.commit({
        "demo/calme.wav": SON,
        "sons_autorises.txt": b"# Sons choisis\n" + autoriser("demo/calme.wav", SON),
    })

    assert resultat.returncode == 0, resultat.stderr


def test_un_autre_son_sous_un_nom_autorise_est_refuse(depot):
    resultat = depot.commit({
        "demo/calme.wav": b"une autre voix",
        "sons_autorises.txt": autoriser("demo/calme.wav", SON),
    })

    assert resultat.returncode != 0
    assert "demo/calme.wav" in resultat.stderr


def test_un_fichier_ordinaire_est_accepte(depot):
    resultat = depot.commit({"notes.md": b"du texte"})

    assert resultat.returncode == 0, resultat.stderr
