"""
Mesures sur plusieurs graines - partie d'Ethan.

mesurer() joue une partie par graine, comme lancer_serie() de etape1.py, mais
en gardant l'historique de la part de rouge (pour les graphiques) et en
acceptant tous les paramètres du moteur (gains, apparier, une règle par agent...).
Le résumé reprend resumer() et afficher() d'Amine, pour que les étapes 1, 2 et 3
s'affichent de la même façon et se comparent facilement.
"""
from moteur import jouer_partie
from etape1 import resumer, afficher


def mesurer(regles, graines, **params):
    """Joue une partie par graine avec les mêmes règles et les mêmes paramètres
    (n_agents, max_tours, taille_memoire, gains...). Renvoie la liste des résultats."""
    resultats = []
    for graine in graines:
        resultats.append(jouer_partie(regles, graine, garder_historique=True, **params))
    return resultats


def afficher_mesures(nom, resultats, params):
    """Affiche le résumé d'une série de parties, au même format que l'étape 1."""
    afficher(nom, resumer(resultats), params)
