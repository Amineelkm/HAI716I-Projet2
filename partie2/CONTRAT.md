# Contrat entre les fichiers (partie 2, sujet B)

Ce contrat permet à chacun de coder sans attendre l'autre. Toute modification se décide à deux et se note dans les deux journaux.

## Couleurs

`moteur.py` définit `ROUGE = "R"`, `BLEU = "B"` et `autre(couleur)`.

## Mémoire

La mémoire d'un agent est une **liste d'`Observation`**, de la plus ancienne à la plus récente :

```python
Observation(ma_couleur, couleur_partenaire, gain)
```

Pour tester une règle sans le moteur, on fabrique une fausse mémoire :

```python
from moteur import Observation, ROUGE, BLEU
memoire = [Observation(ROUGE, BLEU, -1), Observation(ROUGE, ROUGE, 1)]
```

## Règle de mise à jour

```python
def ma_regle(memoire, couleur, rng) -> couleur
```

- `memoire` : liste d'`Observation` (peut être vide) ;
- `couleur` : couleur portée actuellement ;
- `rng` : un `random.Random` à utiliser pour tout tirage (jamais le module `random` directement, sinon la graine ne suffit plus à refaire l'expérience) ;
- renvoie `ROUGE` ou `BLEU`.

Un agent têtu, c'est la règle `lambda memoire, couleur, rng: couleur`.

## Moteur

```python
jouer_partie(regles, graine, n_agents=100, max_tours=1000,
             taille_memoire=None, gains=gains_plus_moins_un,
             apparier=appariement_aleatoire, garder_historique=False,
             remise_a_zero=None) -> dict
```

- `regles` : une règle pour tous, ou une liste d'une règle par agent (populations mélangées, têtus) ;
- `taille_memoire` : `None` = illimitée, un entier k = on garde les k dernières observations, ou une liste d'une taille par agent (ajout étape 3, Mémoire) ;
- `remise_a_zero` : `None` = jamais, sinon toutes les mémoires sont effacées tous les k tours (ajout étape 3, Mémoire) ;
- `gains(i, ma_couleur, couleur_partenaire) -> nombre` : gain de l'agent `i` ;
- `apparier(n, rng, tour) -> liste de paires (i, j)` : un agent absent des paires ne joue pas ce tour ;
- les agents mettent tous à jour leur couleur **en même temps**, après le tour.

Résultat renvoyé :

| Clé                   | Contenu                                                                             |
| --------------------- | ----------------------------------------------------------------------------------- |
| `graine`              | la graine utilisée                                                                  |
| `converge`            | `True` si tous ont la même couleur à la fin                                         |
| `tours`               | nombre de tours joués                                                               |
| `couleur_finale`      | `"R"`, `"B"` ou `None` si pas de convergence                                        |
| `part_rouge_initiale` | proportion de rouge au départ                                                       |
| `part_rouge_finale`   | proportion de rouge à la fin                                                        |
| `historique`          | liste de la part de rouge à chaque tour (si `garder_historique=True`, sinon `None`) |
| `couleurs_finales`    | liste des couleurs des agents à la fin (ajout étape 3, pour dessiner la grille)     |

Ajouts de l'étape 3 : uniquement des paramètres optionnels et une clé de résultat en plus, donc les scripts déjà écrits marchent sans changement. Le voisinage est une fonction `apparier` fournie par `voisinage.py` (`appariement_grille(cote, torique)`).
