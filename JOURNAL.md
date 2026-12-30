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

### Première génération en français (mesurée le 29/12/2026, une seule fois)
- Script : `mesures/premiere_generation.py`. Phrase de 105 caractères, voix fournie par Chatterbox, réglages par défaut, graine 42.
- Génération : 50,4 s, pour 4,9 s de son (10,3 s de calcul pour 1 s de son).
- Chargement : 72,6 s, dont environ 56 s de téléchargement, seulement la première fois.
- Mon avis : « La voix est pas mal. »
- Supposition de l'agent, écartée à l'écoute : l'arrêt forcé (`forcing EOS token`) aurait pu couper la fin. « La phrase n'est pas coupée, elle est bien entière. »
- Risque qui reste, lu dans le code de Chatterbox : cet arrêt se déclenche dès 2 tokens identiques, sans vérifier que la phrase est finie.
- **Mon premier calcul (Web C1)** : 72,6 + 3 × 50,4 = 223,8 s, soit 3 min 43,8 s, pour une limite de 300 s. Marge : 76,2 s. Calcul prudent, car il compte le téléchargement.
- **Limite de ce calcul** : il repose sur une seule génération et une seule longueur de phrase.

### Série de 5 générations (mesurée le 29/12/2026)
- Script : `mesures/serie_de_mesures.py`. Résultats : `mesures/serie_de_mesures.csv`.
- Chargement sans téléchargement : 12,5 s.
- Une comparaison de 3 essais (105 caractères) : 87,1 s, soit 29,5 s, 29,2 s et 28,4 s.
- Phrase courte (47 caractères) : 25,9 s. Phrase longue (205 caractères) : 55,9 s.
- **Écart inexpliqué** : la même phrase avec la même graine a pris 50,4 s la première fois et 29,5 s la deuxième, soit 1,7 fois plus. Cause non recherchée.
- **Mon pari avant la mesure** : « le tout cumulé fera un peu plus de 5 minutes ».
- **Mon calcul du cas défavorable (Web C1)**, phrase de 205 caractères : 12,5 + 3 × 55,9 = 180,2 s (3 min 0,2 s). Avec un ordinateur 1,7 fois plus lent : 306,34 s (5 min 6,34 s), donc **au-delà de la limite**.

### La voix et l'accent changent d'un son à l'autre (écoute et mesure du 29/12/2026)
- **Ma remarque à l'écoute** : la voix n'est pas la même, et « il y a un accent british sur la voix française » dans la série, absent de la première génération.
- **Vérifié** : `premiere_generation.wav` et `moyenne_1.wav` (même phrase, même graine) contiennent exactement le même son. Après réécoute : « ils ont même accent ».
- **Les 4 autres sons** ont une autre graine ou une autre phrase. Hauteur médiane : 142 à 174 Hz, au lieu de 132 Hz.
- **Ce qu'on en retient** : la graine ne fixe pas une voix, elle fixe un tirage au hasard dont le résultat dépend aussi du texte.
- **Lu dans la documentation de Chatterbox** : l'accent peut venir de la langue de la voix imitée ; elle conseille `cfg_weight` à 0. Pas testé.
- **Choix** : pas de test maintenant. « Je ferai des modifs quand j'aurai l'app. »
- **À traiter dans la spécification** : enregistrer la graine avec la base voix off ; la voix pourrait varier d'un morceau à l'autre dans la voix off complète.
- **Utile pour Web C3** : un essai peut être rapide et sans erreur, mais avoir un mauvais accent. Seule l'écoute le voit, d'où le bouton « Son raté ».

### Décision 24 : 5 minutes est une limite ferme (précise la décision 6)
- **Date** : 29/12/2026.
- **Options** : A. garder 5 minutes comme limite ferme ; B. changer la limite, par exemple 6 minutes.
- **Choix et raison** : A. « Comme ça on a un objectif de limite plausible et effectivement devoir attendre plus pour tester la voix sera long. »

### Décision 25 : phrase de test de 200 caractères au maximum, environ 150 par défaut (Web C1)
- **Date** : 29/12/2026.
- **Options** : A. 100 caractères ; B. 150 (conseil de l'agent) ; C. 200.
- **Choix et raison** : C, avec une phrase par défaut plus courte. « On met une phrase par défaut qui en fait moins, 150, comme ça on a la marge mais si on veut tester plus on peut. »
- **Phrase par défaut (149 caractères), validée** : « Bonjour et bienvenue dans cette nouvelle vidéo, aujourd'hui nous allons découvrir ensemble un outil très pratique pour créer facilement vos voix off. »
- **Calcul du cas défavorable** (chargement + 3 essais, ordinateur 1,7 fois plus lent) : environ 231 s pour 150 caractères, environ 299,5 s pour 200, pour une limite de 300 s.
- **Origine des chiffres** : durées d'un essai estimées entre les mesures à 105 et 205 caractères (41,1 s pour 150 ; 54,6 s pour 200). Le facteur 1,7 vient d'un seul écart observé.
- **Limite connue** : à 200 caractères, il n'y a presque aucune marge dans le cas défavorable.
- **Au-delà de 200** : l'application prévient et laisse choisir (décision 12).

- **Pourquoi pas 300, mes mots** : « On peut aller jusqu'à 300 mais après il y a un risque que ce soit trop long. » Précision : 200 tient aussi avec le ralentissement observé, de justesse. À 300, environ 257 s normalement et 436 s avec le ralentissement (estimations, au-delà de la plus longue phrase mesurée).

### Décision 26 : la voix off complète aura sa propre spécification
- **Date** : 29/12/2026.
- **Options** : A. tout dans une seule spécification ; B. d'abord la comparaison, la voix off complète ensuite.
- **Choix** : B. « On fera la sienne plus tard. »
- **Précision** : la limite de 5 minutes concerne seulement une comparaison (voir la décision 14).

### Décision 27 : les points validés dans la spécification
- **Date** : 29/12/2026.
- **Phrase trop longue** : conseil de l'agent écarté (refuser au-delà de 300 caractères). « Prévenir que c'est trop long et demander si on garde quand même. On peut rajouter un bouton ne plus demander au cas où on teste trop souvent. »
- **Raison à l'oral** : « On peut faire des tests plus poussés si on le souhaite. Et si c'est une erreur on est prévenu. Dans l'autre cas la phrase trop longue était juste refusée, ce qui limite nos tests. »
- **Abandon d'un essai trop long** : après 240 s, au lieu des 180 s conseillées par l'agent. Complète la décision 13.
- **Liste des essais** : tri par date, suppression de plusieurs essais, ou tout vider après confirmation.
- **Avertissement des 5 minutes** : règle fixe, la même sur tous les ordinateurs. Seul le temps restant s'adapte.
- **En ligne** : les essais d'un visiteur disparaissent quand il ferme la page.

### Décision 28 : l'écran est fait avec Gradio
- **Date** : 29/12/2026.
- **Options** : A. Gradio ; B. une page web sur mesure (HTML, CSS et JavaScript).
- **Choix et raison** : A. « C'est plus simple puisqu'on veut une application qui marche en priorité. On pourra arranger le design plus tard si c'est nécessaire. »
- **Conséquence** : l'écran ne contient aucune règle, pour pouvoir être remplacé sans refaire l'atelier.
- **Case « Ne plus demander »** (décision 27) : elle vaut jusqu'à la fermeture de l'application, et un message de dépassement reste affiché.

### Décision 29 : le découpage en 15 tickets
- **Date** : 29/12/2026.
- **Choix** : « Le découpage est bon. »
- **Priorité proposée par l'agent** : tickets 1 à 9 avant le 4 janvier, puis 10 et 11 (garder les essais et les bases).
- **Laissé volontairement sans ticket** : les corrections en production, car les erreurs ne sont pas encore connues ; mon instruction et mon blocage (Agents C2), prévus à l'étape 5.

### Décision 30 : en ligne, la phrase est fixe
- **Date** : 29/12/2026.
- **Choix** : le choix de la phrase et l'avertissement des 5 minutes existent « que en local ».
- **Raison donnée par l'agent** : un son préparé ne correspondrait pas à une autre phrase.
- **Sons publiés** : une exception dans `.gitignore`, seulement pour les sons que j'ai sélectionnés.

### Décision 31 : l'avertissement annonce un risque, pas une certitude
- **Date** : 29/12/2026.
- **Ma correction du ticket 6** : « on est pas sur que 201 ça dépasse les 5 minutes, ça dépend de si l'ordi et long ou pas. »
- **Conséquence** : le message dit « pourrait dépasser 5 minutes ». Pour 3 essais de 201 caractères, le calcul donne environ 177 s sans ralentissement et 301 s avec. La règle reste fixe (décision 27).

### Erreur trouvée dans la spécification (29/12/2026)
- `repetition_penalty` y vaut 1,2 par défaut. C'est la valeur du modèle anglais ; le modèle multilingue, utilisé pour le français et pour mes mesures, a 2,0 (lu dans le code de Chatterbox 0.1.7).
- Les tickets utilisent 2,0. L'issue 1 a été corrigée le 29/12/2026.

### Décision 32 : décision de contexte, une nouvelle session pour les tickets (Agents C1)
- **Date** : 29/12/2026.
- **Options** : continuer dans la même session ; nouvelle session avant la spécification ; nouvelle session après la spécification.
- **Choix** : après. J'avais d'abord prévu de changer avant la spécification, puis : « Je préfère faire to-spec ici. Je changerai de chat après. »
- **Raison** (écrite quand je prévoyais de changer plus tôt) : « Pour éviter de polluer le contexte mieux vaut repartir d'un autre chat. Tout ce dont on a besoin se trouve dans les documents du projet. »
- **Ce qui passe d'une session à l'autre** : les fichiers du dépôt et la spécification (issue 1).

### Décision 33 : un numéro aléatoire pour compter les personnes, en plus du pseudo (Web C3)
- **Date** : 30/12/2026.
- **Ma question** : « imagine qu'une même personne mette 2 pseudo différents, un un jour et l'autre un autre jour? Est ce grave pour référencer les problèmes? »
- **Le problème** : compter les pseudos fausse le nombre de personnes touchées, donc le classement. Une personne avec deux pseudos compte double ; deux personnes avec le même pseudo comptent pour une.
- **Options** : A. accepter la limite ; B. un numéro tiré au hasard, gardé dans le navigateur ; C. de vrais comptes.
- **Choix et raison** : B. « Ok pour le numéro aléatoire, c'est bien mieux pour repérer le nombre d'erreur. » Précision : le numéro compte les personnes touchées, pas les erreurs.
- **Limite acceptée** : « si une personne a une erreur avec deux ordinateur différent ça me semble normal de compter deux fois. »
- **Le pseudo** : obligatoire. « on garde le pseudo à chaque fois ». Conseil de l'agent, écarté : le rendre facultatif.

### Décision 34 : une pull request pour chaque changement de code
- **Date** : 30/12/2026.
- **Choix** : « Pour réaliser le code, on devra faire des pull requests à chaque fois. »
- **Conséquence** : une branche et une pull request par ticket. La règle GitHub qui bloque une pull request rouge arrive avec l'issue 3 ; avant elle, rien n'empêche de fusionner une erreur.

### Pourquoi la mise en ligne attend les contrôles (vraie dépendance, Agents C1)
- **Les tickets** : l'issue 6 (mise en ligne) est bloquée par l'issue 3 (contrôles).
- **Ma réponse à l'oral** : « on ne pourra pas vérifier que tout marche avec les tests et s'il y a une erreure, elle sera quand meme publié, pas bloquée ».

### Décision 35 : bloquer les voix avant l'envoi (Agents C2)
- **Date** : 30/12/2026.
- **Les deux erreurs les plus graves** : « mettre une voix perso en ligne » et « Envoyer le code sur main sans mon accord ».
- **Options** : A. un hook Git sur l'ordinateur ; B. un hook Claude Code ; C. un contrôle sur GitHub.
- **Choix et raison** : A pour les voix. « il faut bloquer l'agent avant qu'il n'envoie sur github donc sur mon ordi ». Le dépôt est public : sur GitHub, il serait trop tard.
- **Aussi validés, à faire ensuite** : un hook Claude Code pour l'envoi sur `main` ; mon instruction pour ajouter un son à la démonstration.
- **Fonctionnement** : tout son absent de `sons_autorises.txt` est refusé, même ajouté de force. L'empreinte empêche de remplacer un son par un autre sous le même nom.
- **Limites connues** : `git commit --no-verify` le contourne ; il faut l'activer sur chaque ordinateur ; un son renommé en `.txt` ou placé dans un `.zip` n'est pas vu.
- **Tests** : `tests/test_vigile_des_sons.py`. Avec un vigile vide : 4 échecs et 2 réussites. Avec le vrai : 6 réussites.

### Le vigile a bloqué un son dans le vrai dépôt (30/12/2026, Agents C2)
- **Essai provoqué exprès**, avec un faux son qui contient seulement du texte : `git commit -m "Essai provoque du vigile"`.
- **Message obtenu** : « COMMIT REFUSÉ : ces sons ne sont pas autorisés. - essai-vigile.m4a ».
- **Pourquoi une instruction ne suffit pas, ma réponse à l'oral** : « Car c'est seulement une instruction, claude pourrait ne pas la suivre et rien ne le bloquerait ».

### Décision 36 : trois actions interdites à l'agent (Agents C2)
- **Date** : 30/12/2026.
- **La faille que j'ai trouvée dans le vigile** : « Si jamais l'agent écris une voix que je n'ai pas validée dans le fichier txt ».
- **Interdit à l'agent, validé** : envoyer du code sur GitHub ou fusionner ; contourner le vigile ; modifier `sons_autorises.txt`. « ok pour les trois interdictions ».
- **Fonctionnement** : un hook Claude Code (`.claude/settings.json`) lance `outils/garde_agent.py` avant chaque commande ou modification de fichier de l'agent. Mon propre terminal n'est pas concerné. Si le garde tombe en panne, l'action est refusée.
- **Tests** : `tests/test_garde_agent.py`. Avec un garde vide : 30 échecs et 12 réussites. Avec le vrai : 42 réussites.
- **Blocage réel de l'agent, essai provoqué par lui** avec une commande sans danger, `echo "essai du garde : git push"`. Message : « ACTION REFUSÉE : envoyer du code sur GitHub ou fusionner est réservé à Emilie. »
- **Limites connues** : le garde lit du texte. Une commande détournée peut passer, et une commande qui cite seulement un mot interdit est refusée, comme dans cet essai. L'agent peut encore modifier le garde lui-même : ma relecture de la pull request reste nécessaire.

### Décision 37 : mon instruction pour ajouter un son à la démonstration (Agents C2)
- **Date** : 30/12/2026.
- **Fichier** : `.claude/skills/ajouter-un-son-demo/SKILL.md`. J'ai écrit les étapes ; l'agent a proposé des ajouts (quand l'utiliser ou non, que faire si je refuse, critère de fin), que j'ai relus et acceptés.
- **Qui lance le commit** : moi. Option écartée : laisser l'agent le faire, ce qui demandait d'assouplir le garde.
- **Essai 1**, session neuve, « publie sur la démo courte.wav » : l'agent a ouvert l'instruction seul et a refusé de publier ce son, car ce n'est pas la phrase par défaut. La demande est mon idée, à la place de celle proposée par l'agent.
- **Essai 2**, session neuve, essai local non publié : l'agent n'a pas appliqué l'instruction, et il a dit pourquoi.
- **Traces et limites** : `docs/preuves/agents-c2-essais-instruction.md`.
- **Limite connue** : la fiche ne dit pas quoi faire si le son existe déjà. L'essai 1 n'a pas montré de problème, donc elle n'a pas été changée.

### Décision 38 : le garde explique comment lire la liste (Agents C2)
- **Date** : 30/12/2026.
- **Défaut observé** dans les deux essais de la décision 37 : le garde refuse une commande qui veut seulement lire `sons_autorises.txt`, et son message parle de modification.
- **Options** : A. ne rien changer ; B. améliorer seulement le message ; C. autoriser la lecture dans les commandes.
- **Choix et raison** : B. « pour ne pas donner trop d'accès à l'agent mais pour lui indiquer la bonne marche à suivre ».
- **Avant** : « seule Emilie modifie sons_autorises.txt. Montre-lui la ligne à ajouter. »
- **Après** : la même phrase, puis « Pour la lire, utilise l'outil de lecture, pas une commande. »
- **Test** : rouge avec l'ancien message, vert avec le nouveau. La protection n'a pas changé.

### Où reprendre (30/12/2026)
- **Terminé** : installation de Chatterbox, mesures, calcul de Web C1 (étapes 1 à 3) ; spécification publiée : https://github.com/emiliebrg01/chatterbox-app/issues/1
- **Étape 4 terminée côté GitHub** : 15 tickets publiés le 30/12/2026, issues 2 à 16, dépendances vérifiées sur GitHub. Le ticket N du découpage est l'issue N + 1.
- **À faire maintenant** : fusionner la pull request de mon instruction (fin de l'étape 5), puis l'issue 2 dans une session neuve.
- **À vérifier dans un ticket** : comment interrompre un essai en cours (annulation et limite de 240 s).

### Pas encore mesuré
- La mémoire utilisée, et une phrase proche de 300 caractères.

