"""Générer une phrase en français et mesurer le temps que cela prend.

Le premier lancement télécharge le modèle (environ 3,2 Go).
"""

import time
from pathlib import Path

import torch
import torchaudio
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

PHRASE = "Bonjour et bienvenue dans cette nouvelle vidéo, aujourd'hui nous allons découvrir un outil très pratique."
GRAINE = 42  # même graine = même tirage au hasard, pour pouvoir comparer
SORTIE = Path(__file__).parent / "premiere_generation.wav"

debut = time.perf_counter()
modele = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
duree_chargement = time.perf_counter() - debut

torch.manual_seed(GRAINE)
debut = time.perf_counter()
son = modele.generate(PHRASE, language_id="fr")
duree_generation = time.perf_counter() - debut

torchaudio.save(str(SORTIE), son, modele.sr)
duree_son = son.shape[-1] / modele.sr

print(f"Phrase             : {len(PHRASE)} caractères")
print(f"Chargement         : {duree_chargement:.1f} s (téléchargement compris la première fois)")
print(f"Génération         : {duree_generation:.1f} s")
print(f"Durée du son       : {duree_son:.1f} s")
print(f"Calcul par seconde : {duree_generation / duree_son:.1f} s de calcul pour 1 s de son")
print(f"Fichier            : {SORTIE}")
