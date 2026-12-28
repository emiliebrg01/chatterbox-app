# Journal des décisions

Chaque entrée dit ce qui est décidé, ce qui est écarté et pourquoi.
Les phrases entre guillemets sont mes mots.

## 28/12/2026 - Cadrage de départ

### Décision 1 : Chatterbox est mon projet de preuve
- **Options** : A. tout sur Chatterbox ; B. Chatterbox avec OceENS en secours ; C. OceENS pour Web C2.
- **Choix** : Chatterbox. « On oublie OcéENS pour l'instant, on reviendra dessus seulement si on manque de temps. »
- **Raison à l'oral** : "Je préfère repartir depuis du début avec un projet à moi qui me permettra de bien tout comprendre."

### Décision 2 : utiliser les skills de Matt Pocock
- **Choix** : le plugin `mattpocock-skills` 1.3.1, déjà installé, avec les règles écrites dans `CLAUDE.md`.
- **Raison** : "C'est ceux qu'on a vu en cours et ils rentrent parfaitement dans le cadre du cours et des compétences attendues"
- **Écarté** : `/implement-spec`, « qui fait trop d'un coup ».

### Précisions que je rapporte du professeur (données à l'oral)
- La limite est le 4 janvier 2027.
- Agents C3 : « il faut trouver un bug, la commande qui le reproduit et une fausse piste qu'elle t'a permis d'écarter ». Cela remplace le bug du dépôt partagé cité dans la grille.
- Web C3 : ce n'est « pas grave s'il n'y a pas beaucoup de testeurs ».

### Relevé de l'ordinateur (mesuré)
- Intel Core i5-1135G7, 4 coeurs, 8 threads. Pas de carte NVIDIA.
- Mémoire : 15,8 Go, dont 4,2 Go libres au moment du relevé. Disque : 381 Go libres.
- Python 3.12.10 et Git 2.56 présents. Docker, GitHub CLI et ffmpeg absents.

### Relevé de Chatterbox (lu dans son dépôt, version 0.1.7)
- Demande Python 3.10 ou plus ; testé par ses auteurs avec Python 3.11 sur Debian, pas sur Windows.
- Le dépôt est une archive sans support ni mises à jour. Licence MIT.
- Le français passe par le modèle multilingue. Le modèle Nano, prévu pour le processeur, ne parle qu'anglais.
- `multilingual_app.py`, ligne 235 : `text_input[:300]` coupe le texte à 300 caractères.
- Chaque fichier audio contient un filigrane inaudible (PerTh).

### Pas encore mesuré
- La durée d'une génération en français et la mémoire utilisée.
