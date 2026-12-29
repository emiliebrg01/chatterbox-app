# Journal des décisions

Chaque entrée dit ce qui est décidé, ce qui est écarté et pourquoi.
Les phrases entre guillemets sont mes mots.

## 28/12/2026 - Cadrage de départ

### Décision 1 : Chatterbox est mon projet de preuve
- **Options** : A. tout sur Chatterbox ; B. Chatterbox avec OceENS en secours ; C. OceENS pour Web C2.
- **Choix** : Chatterbox. « On oublie OcéENS pour l'instant, on reviendra dessus seulement si on manque de temps. »
- **Raison à l'oral** : "Je préfère repartir du début avec un projet à moi qui me permettra de bien tout comprendre."

### Décision 2 : utiliser les skills de Matt Pocock
- **Choix** : le plugin `mattpocock-skills` 1.3.1, déjà installé, avec les règles écrites dans `CLAUDE.md`.
- **Raison** : "C'est ceux qu'on a vu en cours et ils rentrent parfaitement dans le cadre du cours et des compétences attendues"
- **Écarté** : `/implement-spec`, « qui fait trop d'un coup ».

### Décision 3 : le problème à résoudre a changé pendant l'entretien
- **Supposition de l'agent** : le problème principal était les textes longs, coupés à 300 caractères.
- **Mon vrai besoin** : « Ce qui me gêne vraiment c'est de ne pas pouvoir expérimenter les différents paramètres pour trouver la meilleure voix. » « J'aimerais pouvoir tester de nouvelles options avec ce modèle pour l'améliorer. »
- **Aujourd'hui** : "Claude écrit un fichier Python, que je lance pour créer la voix off avec mon modèle."
- **Utile pour** : Agents C1, l'entretien a corrigé la demande de départ.

### Décision 4 : chercher la voix par comparaison
- **Options** : A. un essai à la fois ; B. plusieurs essais côte à côte ; C. recherche automatique.
- **Choix** : B. « J'aimerais comparer au moins deux essais en même temps, voire 3 si c'est possible. »
- **Conseil de l'agent, écarté** : 4 essais à la fois.
- **Raison à l'oral** : Pas A car le but est de comparer différentes versions facilement. Pas C car les tests avec claude pour choisir les meilleurs paramêtre n'était pas concluant.

### Décision 5 : aller jusqu'à la voix off, en deux temps
- **Options** : A. garder seulement la base voix off ; B. aller jusqu'à la voix off complète.
- **Choix** : « B en deux temps ». D'abord comparer et enregistrer une base voix off, ensuite créer la voix off complète.
- **Si le temps manque** : la voix off complète est la partie à réduire.
- **Raison à l'oral** : Le but principal est de comparer pour choisir la meilleure base de voix, mais si on veut une application vraiment utile, on peut envisager de tout faire dessus.

### Décision 6 : l'exigence chiffrée (Web C1)
- **Exigence** : les 3 essais d'une comparaison, pour une seule phrase de test, sont prêts en 5 minutes au maximum.
- **Mes mots** : « Pour une seule phrase oui 5 minutes max. »
- **Options écartées** : 1 minute ; 15 minutes ou plus.
- **Fixée avant toute mesure** : la durée réelle sur mon ordinateur est encore inconnue.
- **Raison à l'oral** : Avec la version de claude ça mettait environ 5 minutes, il ne faut pas que ce soit plus long.
- **Précision du 29/12/2026** : ces 5 minutes sont un souvenir, pas une mesure. « C'était sur l'autre ordi pour une phrase générée (environ). » L'exigence porte sur 3 essais : elle demande donc d'aller environ 3 fois plus vite que ce souvenir.

### Décision 7 : accès protégé et voix privées
- **Options** : A. aucun accès protégé ; B. un nom et un code, prévus pour plusieurs personnes ; C. inscription ouverte à tous (écartée aussi).
- **Choix** : B.
- **Raison** : « Je ne veux pas que ma voix soit utilisée par d'autres. »
- **Règle ajoutée** : « Il faudrait que n'importe qui puisse utiliser le code de l'app s'il le souhaite, mais que les voix générées restent en local sur son ordi ou sur un compte privé. »
- **Limite connue pour Web C3** : « Je pense que je serai la seule à tester. » Le classement par personnes touchées sera donc faible, et je dois le dire à l'oral. Tout compte de test sera signalé comme tel.

### Décision 8 : où tourne l'application
- **Choix** : « Vraie application en local et démonstration en ligne. »
- **Détail, options écartées et conséquences** : `docs/adr/0001-vraie-application-locale-demonstration-en-ligne.md`.
- **À demander au professeur** : la démonstration en ligne avec un faux moteur vocal convient-elle pour Web C3 ? En attente de réponse.

### Décision 9 : tous les réglages sont modifiables
- **Conseil de l'agent, écarté** : laisser de côté `repetition_penalty`, `min_p` et `top_p`.
- **Choix et raison** : « Le but est de tester au maximum, même si on ne sait pas ce que feront les 3 autres réglages. »
- **Précaution** : la graine est la même pour tous les essais, sauf si je la change exprès.

### Décision 10 : la fenêtre de comparaison
- **Mon idée** : trois parties. La première est la base actuelle ; les deux autres sont préremplies avec les mêmes valeurs. « On peut en modifier un ou plusieurs, au choix (c'est mieux un si effectivement on veut bien comparer). »
- **Écoute** : directement dans la fenêtre, un par un, à la suite ou en boucle.
- **Ajouts proposés par l'agent et acceptés** : réglages changés signalés et comptés ; bouton « Garder cette base » ; plage conseillée pour chaque réglage.
- **Écarté** : un seul réglage modifiable à la fois ; des valeurs différentes proposées d'office par l'application.

### Décision 11 : plusieurs bases voix off
- **Mon besoin** : « avoir la possibilité d'enregistrer une voix et de pouvoir en recréer de nouvelles, si on veut en faire des différentes. »
- **Choix** : sauvegarder autant de bases que je veux, chacune avec un nom ; « le micro dans un deuxième temps ».
- **Garder un essai** : l'application demande s'il remplace la base ouverte ou s'il en crée une nouvelle.
- **Accord** : l'application fait confirmer que la voix est la mienne, ou que la personne est d'accord.

### Décision 12 : pendant la génération
- **Écoute** : un bouton play apparaît sur chaque essai dès qu'il est prêt. Rien ne se lance tout seul : « il faut appuyer sur un bouton play pour écouter. »
- **Temps restant** : affiché, calculé à partir des durées mesurées sur l'ordinateur.
- **Au-delà de 5 minutes** : l'application prévient avant de commencer et laisse choisir (continuer, raccourcir la phrase, passer à 2 essais). C'est le point où la conception ne tient plus (Web C1).
- **Essai identique déjà généré** : le son est repris. Le calcul des 5 minutes compte quand même 3 essais à générer.
- **Annulation** : les essais terminés restent écoutables. À vérifier : peut-on interrompre l'essai en cours ?

### Décision 13 : quand un essai rate
- **Les autres essais continuent**, et mes réglages ne sont pas perdus : je peux corriger et relancer cet essai seul.
- **Message simple** dans la partie de l'essai raté, avec les réglages utilisés et un bouton « Réessayer ».
- **Limite de temps par essai** : valeur à fixer après la mesure.
- **Erreur enregistrée** avec le nom d'utilisateur, l'essai et les réglages, jamais avec la phrase ni le son (Web C3).
- **Bouton « Son raté »** : pour signaler un son généré sans erreur mais mauvais à l'oreille, que l'application ne peut pas voir seule.

### Décision 14 : la voix off complète (deuxième temps)
- **Longueur** : « mes vidéos font entre 1 et 2 minutes ».
- **Découpage** : en morceaux de phrases entières, sous 300 caractères, sans perdre de mot.
- **Reprise** : j'écoute chaque morceau et je ne refais que ceux qui sont ratés.
- **Résultat** : les morceaux sont recollés avec une courte pause, dans un seul fichier `.wav`.
- **Attente** : la limite de 5 minutes ne s'applique pas ; le temps estimé est affiché avant de commencer.

### Décision 15 : zéro euro
- **Contrainte ferme** : « Je ne veux rien payer du tout dans tous les cas. »
- **Conséquence** : hébergement, suivi des erreurs et contrôles automatiques doivent tous tenir dans une offre gratuite, sans carte bancaire si possible.

### Décision 16 : la démonstration en ligne, sans code (révise la décision 7)
- **Mon idée** : « une démo en ligne avec les voix de base de Chatterbox et en local la version où on peut mettre notre voix. Comme ça pas besoin de code. »
- **Options** : A. sons préparés à l'avance avec la voix de base ; B. Chatterbox en direct sur le serveur.
- **Choix** : « oui A avec juste un pseudo ».
- **Pourquoi pas B** : chez Hugging Face, créer ce type d'application demande un abonnement payant (lu dans leur documentation le 28/12/2026), ce que la décision 15 interdit.
- **Ce qui change** : le code d'accès de la décision 7 est abandonné. Le pseudo sert à savoir qui a rencontré une erreur (Web C3) ; il ne protège rien, et il n'y a rien de privé à protéger en ligne.
- **En local** : rien ne sort de l'ordinateur, sauf si la case « Envoyer mes erreurs » est cochée. Jamais la phrase, le son ni l'enregistrement.
- **Limite** : la démonstration ne prouve pas la vitesse de Chatterbox. Cette preuve viendra des mesures sur mon ordinateur.
- **Hébergeur envisagé, pas encore choisi** : Render, offre gratuite. À vérifier : inscription sans carte bancaire, deux versions en ligne (staging et production).

### Décision 17 : le français seulement
- **Options** : A. français seulement ; B. français et anglais.
- **Choix** : « oui le français seul me suffit ».
- **Conséquence** : aucun choix de langue dans la fenêtre ; la langue est écrite à un seul endroit du code.

### Décision 18 : seuls les essais sauvegardés sont gardés
- **Révisée par la décision 23** (29/12/2026) : tous les essais sont maintenant gardés.
- **Conseil de l'agent, écarté** : garder tous les essais, avec un bouton pour les vider.
- **Mon choix et ma raison** : « Pour ne pas avoir trop de voix différentes je propose de mettre un bouton sauvegarder si l'une nous plaît. Sinon elle disparaît. »
- **Le bouton** : « Sauvegarder cette base » (remplace « Garder cette base » de la décision 10). Il enregistre les réglages avec un nom, et garde le son de l'essai pour le réécouter.
- **Disparition** : les essais non sauvegardés sont effacés au lancement d'une nouvelle comparaison ou à la fermeture, pas avant.
- **Protection** : si rien n'a été sauvegardé, l'application prévient avant une nouvelle comparaison.
- **Conséquence sur la décision 12** : un essai identique n'est repris que s'il existe encore (comparaison en cours ou base sauvegardée).
- **Le reste** : bases et voix off gardées jusqu'à leur suppression ; supprimer une base demande confirmation et efface vraiment l'enregistrement, sans toucher aux voix off déjà créées ; tout est dans un seul dossier exclu de Git.

### Décision 19 : une licence non commerciale
- **Options** : MIT (tout est permis, même la vente) ; GPL (vente permise, code partagé avec les acheteurs) ; non commerciale (vente interdite sans mon accord) ; aucune licence.
- **Conseil de départ de l'agent, écarté** : MIT.
- **Ma question, qui a changé le choix** : « ça n'existe pas un GPL qui dit que si quelqu'un vend je dois avoir une part ? » Non : aucune licence open source ne peut l'exiger.
- **Choix** : « non commerciale, avec mon pseudo GitHub ». Licence PolyForm Noncommercial 1.0.0.
- **Conséquence** : le code est consultable et utilisable gratuitement hors usage commercial, mais le projet n'est pas « open source » au sens strict. Cela précise la décision 7 (« n'importe qui puisse utiliser le code »).


### Fin de l'entretien de cadrage
- **Résumé validé** : « le résumé me va ».
- **Prochaine étape, pas encore commencée** : installer Chatterbox et mesurer une vraie génération, avant d'écrire la spécification. « On passera à l'installation plus tard. »
- **À demander au professeur** : la démonstration en ligne avec des sons préparés convient-elle pour Web C3 ?

### Décision 20 : décision de contexte, une nouvelle session (Agents C1)
- **Date** : 29/12/2026.
- **Options** : continuer dans la même session ; compactage (résumer la conversation pour continuer) ; délégation à un autre agent ; nouvelle session.
- **Choix et raison** : « Avant de lancer l'installation de Chatterbox, j'ai préféré ouvrir un nouveau chat car la session actuelle devenait longue après le grill with docs. »
- **Ce qui passe d'une session à l'autre** : `CLAUDE.md`, `JOURNAL.md`, `PREUVES.md`, `GLOSSARY.md` et `docs/`.

### Décision 21 : installer la version publiée de Chatterbox
- **Date** : 29/12/2026.
- **Options** : A. version publiée 0.1.7 (PyPI) ; B. copie du dépôt GitHub, modifiable.
- **Choix** : A, dans l'environnement isolé `.venv`, avec Python 3.12.10.
- **Raison** : « Mon application est censée utiliser Chatterbox, pas le modifier, et si on a un bug quelque part ça viendra sûrement de ce qu'on a construit, pas de Chatterbox. De plus je n'ai que mon repo à gérer. »
- **Ce qui ferait passer à B** : un bug dans Chatterbox impossible à contourner depuis l'application. « Je pourrais toujours récupérer le code GitHub après. »

### Décision 22 : corriger le bug du filigrane en imposant setuptools 81.0.0
- **Date** : 29/12/2026.
- **Options** : A. imposer `setuptools` 81.0.0 ; B. installer `perth` depuis GitHub ; C. se passer du filigrane.
- **Choix et raison** : A. « C'est plus simple et on sait que ça marche. »
- **Limite connue** : on reste sur une ancienne version de `setuptools`.
- **Diagnostic complet, avec la fausse piste** : `docs/diagnostics/001-filigrane-none.md`.

### Décision 23 : tous les essais sont gardés dans une liste (révise la décision 18)
- **Date** : 29/12/2026.
- **Options** : A. effacer les essais non sauvegardés (décision 18) ; B. garder tous les essais dans une liste et choisir ceux à supprimer.
- **Choix** : B. « Finalement j'ai changé d'avis [...], le mieux serait de garder tous les tests dans une liste avec les paramètres indiqués et on choisit de les supprimer. »
- **Raison à l'oral** : « Pour ne laisser passer aucune bonne base de voix, il vaut mieux en avoir trop qu'en perdre des biens. »
- **Ce qui disparaît** : l'effacement automatique, et l'avertissement avant une nouvelle comparaison.
- **Ce qui reste** : le bouton « Sauvegarder cette base », qui donne un nom à un essai choisi ; le dossier exclu de Git.
- **Conséquence sur la décision 12** : un essai identique est repris tant qu'il n'a pas été supprimé de la liste.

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

