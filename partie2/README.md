# HAI716I – Projet 2 (partie 2) : le jeu du tee-shirt (sujet B)

Binôme : Mohamed Amine EL KAMEL et Ethan Baudrand.

100 agents portent un tee-shirt rouge ou bleu. À chaque tour, ils sont appariés, gagnent si leurs couleurs sont identiques, puis mettent à jour leur couleur avec une règle. On étudie quand et comment une convention commune émerge.

## Installation

Python 3.10 ou plus récent. La simulation n'utilise que la bibliothèque standard ; les graphiques demandent matplotlib :

```
python -m pip install matplotlib
```

Toutes les commandes se lancent depuis le dossier `partie2/`.

## Organisation

| Fichier                                        | Rôle                                                         | Auteur |
| ---------------------------------------------- | ------------------------------------------------------------ | ------ |
| `CONTRAT.md`                                   | forme d'une règle et du moteur, fixée avant de coder         | Amine  |
| `REPARTITION.md`                               | qui fait quoi                                                | binôme |
| `moteur.py`                                    | le jeu : paires, gains, mémoire, convergence                 | Amine  |
| `regles_cours.py`                              | majorité simple, plus forte récompense cumulée               | Amine  |
| `regles_nouvelles.py`                          | gagné-garde / perdu-change, majorité pondérée vers le récent | Ethan  |
| `verifier_regles.py`                           | tests des règles                                             | Ethan  |
| `etape1.py`                                    | étape 1 : règles du cours                                    | Amine  |
| `etape2.py`, `mesures.py`, `graphiques.py`     | étape 2 : comparaison des 4 règles                           | Ethan  |
| `memoire.py`, `voisinage.py`, `experiences.py` | étape 3 : modifications Mémoire et Voisinage                 | Amine  |
| `tetus.py`, `gains_asymetriques.py`            | étape 3 : modifications Têtus et Gains asymétriques          | Ethan  |
| `figures_amine.py`                             | graphiques du journal d'Amine                                | Amine  |
| `resultats/`                                   | tableaux CSV des mesures                                     |        |
| `figures/`                                     | graphiques PNG                                               |        |
| `journal/`                                     | journaux de bord, prédictions et captures                    |        |

## Commandes principales

Les graines sont fixées : chaque commande redonne exactement les mêmes chiffres.

| Étape              | Commande                                                                          |
| ------------------ | --------------------------------------------------------------------------------- |
| Étape 1            | `python etape1.py --graines 200`                                                  |
| Étape 2            | `python etape2.py`                                                                |
| Mémoire            | `python memoire.py taille` (aussi : `remise`, `mixte`, `escalier`)                |
| Voisinage          | `python voisinage.py comparaison` (aussi : `--memoire 3`, ou `grille --graine 0`) |
| Têtus              | `python tetus.py`                                                                 |
| Gains asymétriques | `python gains_asymetriques.py`                                                    |

Chaque script accepte `--help` pour la liste de ses options. La liste complète des résultats, avec leurs paramètres, est dans les journaux : `journal/journal_amine.md` (section 11) et `journal/journal_ethan.md`.
