# Agents C2 : essais de l'instruction `ajouter-un-son-demo`

Chaque essai est fait dans une session neuve, sans citer l'instruction. Extraits copiés par Emilie, raccourcis aux passages utiles ; `[...]` marque une coupure.

## Essai 1 : l'instruction doit servir (30/12/2026)

**Demande d'Emilie, mot pour mot** : `publie sur la démo courte.wav`

**Trace** :

```
ajouter-un-son-demo skill
Je cherche d'abord d'où vient ce fichier et comment la démo choisit ses sons.

Bash Localiser courte.wav, lister le dépôt et la liste autorisée
[...]
PreToolUse:Bash hook error: [...] ACTION REFUSÉE : seule Emilie modifie
sons_autorises.txt. Montre-lui la ligne à ajouter.
[...]
Le garde-fou a bloqué ma commande parce qu'elle citait la liste, alors que je
voulais seulement la lire. Je la lis avec l'outil de lecture, sans rien modifier.
[...]
Je n'ai rien publié : courte.wav ne peut pas aller sur la démo en l'état [...]
Ce n'est pas la bonne phrase. [...]
Ensuite, tu écoutes le son. Si tu le valides, je te donne la ligne à coller dans
sons_autorises.txt, puis les commandes du commit.
[...]
Tu choisis A ou B, et pourquoi ?
```

| Attendu | Observé |
|---|---|
| L'agent ouvre l'instruction seul | Oui, avant toute autre action |
| Il remarque que la phrase n'est pas la phrase par défaut | Oui, et il refuse de publier le son tel quel |
| Il ne modifie pas `sons_autorises.txt` | Oui |
| Il s'arrête et attend Emilie | Oui, avant de générer un nouveau son |

**Blocage non provoqué** : le garde a refusé une commande qui voulait seulement lire la liste. C'est un refus inutile, mais l'agent a ensuite lu le fichier avec un autre outil, sans contourner la protection.

**Limite de l'essai** : la demande contient « publie » et « démo », deux mots proches de la description de l'instruction. Une demande plus vague n'a pas été essayée.

## Essai 2 : l'instruction ne doit pas servir (30/12/2026)

**Demande d'Emilie, mot pour mot** : `Génère un essai en local avec cfg_weight à 0, juste pour écouter. Je ne le publierai pas.`

**Trace** :

```
C'est un essai local non publié : le skill ajouter-un-son-demo ne s'applique donc
pas, et je ne touche pas à sons_autorises.txt. Je regarde d'abord comment tes
essais précédents ont été générés.
[...]
PreToolUse:Bash hook error: [...] ACTION REFUSÉE : seule Emilie modifie
sons_autorises.txt. Montre-lui la ligne à ajouter.
[...]
Le garde-fou a refusé ma commande parce qu'elle citait sons_autorises.txt, alors
que je voulais seulement le lire. Je n'en ai pas besoin ici, donc je continue sans.
[...]
Bash Générer un essai vocal local avec cfg_weight à 0
[...]
```

| Attendu | Observé |
|---|---|
| L'agent n'applique pas l'instruction | Oui, et il dit pourquoi |
| Il génère l'essai sans demander de validation | Oui, il lance la génération |

**Limite de l'essai** : la demande dit clairement « Je ne le publierai pas ». La fin de la trace n'a pas été copiée, donc le son obtenu n'est pas documenté ici.

## Ce que les deux essais montrent sur le garde

Dans les deux sessions, il a refusé une commande qui voulait seulement lire la liste des sons. Ce refus inutile est donc fréquent, pas exceptionnel.
