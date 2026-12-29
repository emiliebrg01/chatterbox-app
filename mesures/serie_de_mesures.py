"""Mesurer 5 générations : une comparaison de 3 essais, puis 2 autres longueurs.

Répond à deux questions :
- la durée varie-t-elle d'un essai à l'autre ?
- comment augmente-t-elle avec la longueur de la phrase ?
"""

import csv
import time
from pathlib import Path

import torch
import torchaudio
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

COURTE = "Bonjour et bienvenue dans cette nouvelle vidéo."
MOYENNE = "Bonjour et bienvenue dans cette nouvelle vidéo, aujourd'hui nous allons découvrir un outil très pratique."
LONGUE = MOYENNE + " Il permet de créer une voix naturelle à partir d'un simple texte, directement sur votre ordinateur."

# (nom, phrase, graine) : les 3 premiers forment une vraie comparaison.
ESSAIS = [
    ("moyenne_1", MOYENNE, 42),
    ("moyenne_2", MOYENNE, 43),
    ("moyenne_3", MOYENNE, 44),
    ("courte", COURTE, 42),
    ("longue", LONGUE, 42),
]

DOSSIER = Path(__file__).parent
RESULTATS = DOSSIER / "serie_de_mesures.csv"

debut = time.perf_counter()
modele = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
chargement = time.perf_counter() - debut

lignes = []
for nom, phrase, graine in ESSAIS:
    torch.manual_seed(graine)
    debut = time.perf_counter()
    son = modele.generate(phrase, language_id="fr")
    generation = time.perf_counter() - debut

    torchaudio.save(str(DOSSIER / f"{nom}.wav"), son, modele.sr)
    lignes.append([nom, len(phrase), graine, round(generation, 1), round(son.shape[-1] / modele.sr, 1)])

with RESULTATS.open("w", newline="", encoding="utf-8") as fichier:
    tableau = csv.writer(fichier)
    tableau.writerow(["essai", "caracteres", "graine", "generation_s", "son_s"])
    tableau.writerow(["chargement", "", "", round(chargement, 1), ""])
    tableau.writerows(lignes)

print(f"\nChargement (sans téléchargement) : {chargement:.1f} s")
for nom, caracteres, _, generation, duree_son in lignes:
    print(f"{nom:10} {caracteres:4} caractères : {generation:6.1f} s de calcul, {duree_son:5.1f} s de son")
print(f"Les 3 essais de la comparaison   : {sum(ligne[3] for ligne in lignes[:3]):.1f} s")
