# Vraie application en local, démonstration en ligne

La même application tourne à deux endroits. Sur l'ordinateur de la personne, elle utilise le vrai modèle Chatterbox, et les enregistrements de référence et les sons générés y restent. En ligne, elle utilise un faux moteur vocal qui renvoie des sons préparés à l'avance avec la voix de base de Chatterbox. Aucun enregistrement d'un utilisateur n'y est présent : un simple pseudo suffit, sans code d'accès.

La raison est la protection de la voix : « Je ne veux pas que ma voix soit utilisée par d'autres. »

## Options écartées

- **Seulement en local** : aucune voix ne sort, mais il n'y a ni staging ni production.
- **Tout en ligne avec le vrai modèle** : la voix partirait sur un serveur, et il faudrait une machine capable de faire tourner le modèle. Le coût n'a pas été mesuré.
- **En ligne avec le vrai modèle et sa voix de base** : aucune voix privée exposée, mais l'hébergement étudié (Hugging Face Spaces) demande un abonnement payant, et le projet doit rester à zéro euro.

## Conséquences

- Le moteur vocal est une pièce remplaçable : le reste de l'application ne sait pas lequel est utilisé.
- Les pannes du vrai modèle n'apparaissent pas en ligne, ce qui affaiblit la preuve Web C3.
- La démonstration ne prouve pas la vitesse du vrai modèle : cette preuve vient des mesures en local.
- Seuls les réglages et valeurs préparés à l'avance sont disponibles en ligne.
