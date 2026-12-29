# Diagnostic 001 : le filigrane vaut `None`

- **Date** : 29/12/2026
- **Origine** : bug réel, trouvé juste après l'installation de Chatterbox. Il n'a pas été provoqué.
- **Effet** : Chatterbox ne peut pas finir de charger son modèle (lu dans son code), donc aucune voix ne peut être générée.

## La commande qui reproduit le bug (0,4 s)

```powershell
.\.venv\Scripts\python.exe -c "import perth; perth.PerthImplicitWatermarker()"
```

Avant correction, rouge 5 fois sur 5 :

```
TypeError: 'NoneType' object is not callable
```

## Les hypothèses, écrites avant les tests

| Hypothèse | Prédiction | Verdict |
|---|---|---|
| H1, la mienne : « Le filigrane n'existe peut-être plus, comme Chatterbox est archivé » | Son code est absent du dossier installé | **Fausse piste** : `perth_watermarker.py` et le modèle de 37 Mo sont présents |
| H2 : il lui manque un paquet et l'erreur est cachée | Le chargement direct montre une vraie erreur | **Confirmée** : `No module named 'pkg_resources'` |
| H3 : incompatible avec Windows ou Python 3.12 | Le chargement direct cite Windows, une DLL ou la syntaxe | Écartée : fonctionne sur le même ordinateur avec setuptools 81.0.0 |
| H4 : les fichiers du modèle manquent | Fichiers de données absents | Écartée : fichiers présents et chargés |

## La cause

1. `perth` importe `pkg_resources`, un module fourni par `setuptools`.
2. Ce module est absent de `setuptools` 82.0.0 et de la version installée, 84.2.1.
3. `perth/__init__.py` attrape l'erreur (`except ImportError`) et met `None` à la place, d'où un message trompeur.

Preuve, en changeant seulement la version de `setuptools` dans un dossier temporaire :

| setuptools | Résultat |
|---|---|
| 81.0.0 | vert |
| 82.0.0 | rouge |

`pip check` ne voyait rien : `perth` ne déclare pas ce besoin, et pip ne compare que les besoins déclarés.

## La correction et le test de régression

- Correction : `setuptools==81.0.0` dans `requirements.txt`.
- Test : `tests/test_filigrane.py`, écrit avant la correction.

| | Test | Commande d'origine |
|---|---|---|
| Avant (setuptools 84.2.1) | `1 failed in 0.28s` | `TypeError` |
| Après (setuptools 81.0.0) | `1 passed, 1 warning in 4.76s` | code de sortie 0 |

L'avertissement restant annonce que `pkg_resources` est abandonné. Il est attendu : c'est la raison de la version imposée.

## Où ranger la leçon

Dans la structure du projet : la version imposée empêche le bug, et le test le signale s'il revient. Une simple instruction pourrait être oubliée.
