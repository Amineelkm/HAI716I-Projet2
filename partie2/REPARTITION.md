# HAI716I – Projet 2 (partie 2), sujet B : le jeu du tee-shirt – répartition

**Rendu :** push sur ce dépôt avant **dimanche 29 novembre 2026, 23h59**. Tout le code de la partie 2 va dans `partie2/` ; la partie 1 est rangée dans `partie1/`.

| Étape | Amine | Ethan |
| --- | --- | --- |
| **Étape 0 – Contrat** (ensemble, 15 min, vendredi) | Rédige `partie2/CONTRAT.md` (contenu minimal ci-dessous) | Relit et valide le contrat |
| **Étape 1 – Moteur** (`moteur.py`) | Population, paires au hasard, gains, mémoire, détection de la convergence, nombre maximal de tours, graine fixe. Version minimale poussée vendredi soir | — |
| **Étape 1 – Règles du cours** (`regles_cours.py`) | **Majorité simple** et **plus forte récompense cumulée** + leur fiche | — |
| **Étape 1 – Question** | « Quelle couleur l'emporte ? » sur de nombreuses graines (avec `mesures.py`), avec explication | — |
| **Étape 2 – Nouvelles règles** (`regles_nouvelles.py`) | — | **2 règles absentes du cours**, donc ni majorité simple, ni majorité par types, ni communication sur succès, ni plus forte récompense cumulée (ex. gagné-je-garde/perdu-je-change, majorité pondérée vers le récent) + leur fiche, testées sur une fausse mémoire |
| **Mesures et graphiques** (`mesures.py`, `graphiques.py`) | — | Script multi-graines générique (tours avant convergence, parties non convergées, couleur gagnante), **version minimale poussée vendredi soir**, + graphiques (part de rouge au fil des tours, distribution des temps de convergence) |
| **Étape 2 – Comparaison** | — | Les 4 règles : laquelle converge le plus vite, laquelle le plus sûrement, et pourquoi |
| **Étape 3 – Modifications** | **Mémoire** et **Voisinage** (grille), dans `moteur.py` : prédiction, simulation, analyse de l'écart | **Têtus** (une règle « je ne change jamais ») et **Gains asymétriques** (une fonction de gains passée au moteur) : prédiction, simulation, analyse de l'écart |
| **Livrables** | README : structure et commandes de ses simulations | Ses commandes dans sa section du README ; sorties et images des graphiques dans `partie2/figures/` |
| **Journal** | `partie2/journal/journal_amine.md`, avec ses captures | `partie2/journal/journal_ethan.md`, avec ses captures |

**Intégration :** samedi soir, on lance ensemble toutes les mesures sur le moteur final.

## Contenu minimal du contrat

Ce qui doit être fixé vendredi pour que personne n'attende l'autre :

- **Règle :** `regle(memoire, couleur, rng) -> couleur`, sans état. Couleurs `'R'` et `'B'`. La mémoire est une liste de `(ma_couleur, couleur_vue, gain)`, du plus ancien au plus récent : le gain est nécessaire à la plus forte récompense cumulée.
- **`jouer_partie(regles, graine, max_tours, gains=..., apparier=..., taille_memoire=...)`** : `regles` contient **une règle par agent**. C'est ce qui permet de faire les têtus sans toucher au moteur ; pour le jeu de base, on passe la même règle à tous.
- **Gains :** `gains(agent, ma_couleur, couleur_vue) -> nombre`. L'agent est en paramètre parce que le sujet dit qu'une couleur rapporte plus « à certains agents » (cinéma / concert). Par défaut : 1 si même couleur, 0 sinon.
- **Appariement :** `apparier(agents_ou_positions, rng) -> liste de paires`, pour que le voisinage se branche à cet endroit. Par défaut : paires au hasard.
- **Résultat :** tour de convergence ou `None`, couleur finale, part de rouge à chaque tour.
- **Mesures :** `mesurer(regles, graines, **params) -> tableau`, pour qu'Amine puisse écrire ses appels avant que le script soit fini.
- **Valeurs par défaut :** 100 agents, mémoire 10, 1000 tours au maximum, graines 0 à 99.
- **Python 3.9** (version sur le Mac d'Ethan) : pas de `match`, pas d'annotations `X | Y`.

## Règles de travail

- Chacun ne modifie que ses propres fichiers : pas de conflits git. Seule exception, le README, avec une section par personne.
- `git pull` avant de commencer, commits réguliers et petits.
- Toute modification du contrat se décide à deux et est notée dans les deux journaux.
- **Chaque journal couvre tout le projet** : le sujet demande, pour **chaque règle**, son fonctionnement, son origine et quand elle marche bien ou mal. Chacun explique donc aussi les règles et les modifications de l'autre, avec ses propres mots, et reprend ses résultats.
