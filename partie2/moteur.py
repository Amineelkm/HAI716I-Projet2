"""Moteur du jeu du tee-shirt (HAI716I, projet 2 partie 2, sujet B).

Responsable : Amine. Respecte le contrat décrit dans CONTRAT.md.
"""
import random
from collections import namedtuple

ROUGE = "R"
BLEU = "B"
COULEURS = (ROUGE, BLEU)

# Une ligne de mémoire : la couleur que je portais, celle de mon partenaire,
# et ce que j'ai gagné à ce tour.
Observation = namedtuple("Observation", ["ma_couleur", "couleur_partenaire", "gain"])


def autre(couleur):
    """Renvoie l'autre couleur : ROUGE -> BLEU, BLEU -> ROUGE."""
    return BLEU if couleur == ROUGE else ROUGE


def gains_plus_moins_un(i, ma_couleur, couleur_partenaire):
    """Gains par défaut (Shoham et Tennenholtz) : +1 si même couleur, -1 sinon."""
    return 1 if ma_couleur == couleur_partenaire else -1


def gains_zero_un(i, ma_couleur, couleur_partenaire):
    """Variante : +1 si même couleur, 0 sinon (lecture littérale du sujet)."""
    return 1 if ma_couleur == couleur_partenaire else 0


def appariement_aleatoire(n, rng, tour):
    """Forme des paires au hasard parmi les n agents.

    Si n est impair, le dernier agent après mélange ne joue pas ce tour.
    """
    indices = list(range(n))
    rng.shuffle(indices)
    return [(indices[k], indices[k + 1]) for k in range(0, n - 1, 2)]


def tous_pareils(couleurs):
    """Vrai si tous les agents portent la même couleur."""
    return all(c == couleurs[0] for c in couleurs)


def part_rouge(couleurs):
    """Proportion d'agents en rouge (entre 0 et 1)."""
    return sum(1 for c in couleurs if c == ROUGE) / len(couleurs)


def taille_de(taille_memoire, i):
    """Taille de mémoire de l'agent i : None (illimitée), un entier pour tous,
    ou une liste d'une taille par agent (modification Mémoire)."""
    if isinstance(taille_memoire, (list, tuple)):
        return taille_memoire[i]
    return taille_memoire


def jouer_un_tour(couleurs, memoires, regles, rng, tour,
                  gains, apparier, taille_memoire):
    """Joue un tour complet et renvoie les nouvelles couleurs.

    1. on forme les paires ; 2. chacun voit la couleur de son partenaire et
    reçoit son gain ; 3. chacun l'ajoute à sa mémoire ; 4. tous appliquent
    leur règle en même temps (mise à jour simultanée).
    """
    for i, j in apparier(len(couleurs), rng, tour):
        for moi, lui in ((i, j), (j, i)):
            g = gains(moi, couleurs[moi], couleurs[lui])
            memoires[moi].append(Observation(couleurs[moi], couleurs[lui], g))
            k = taille_de(taille_memoire, moi)
            if k is not None and len(memoires[moi]) > k:
                memoires[moi].pop(0)  # on oublie l'observation la plus ancienne
    return [regles[i](memoires[i], couleurs[i], rng) for i in range(len(couleurs))]


def jouer_partie(regles, graine, n_agents=100, max_tours=1000,
                 taille_memoire=None, gains=gains_plus_moins_un,
                 apparier=appariement_aleatoire, garder_historique=False,
                 remise_a_zero=None):
    """Joue une partie complète, jusqu'à la convergence ou max_tours.

    regles : une règle (la même pour tous) ou une liste d'une règle par agent.
    taille_memoire : None, un entier, ou une liste d'une taille par agent.
    remise_a_zero : si k, toutes les mémoires sont effacées après chaque k-ième tour.
    Renvoie un dictionnaire décrit dans CONTRAT.md.
    """
    rng = random.Random(graine)
    if callable(regles):
        regles = [regles] * n_agents
    if len(regles) != n_agents:
        raise ValueError("il faut une règle par agent")

    couleurs = [rng.choice(COULEURS) for _ in range(n_agents)]
    memoires = [[] for _ in range(n_agents)]
    rouge_initial = part_rouge(couleurs)
    historique = [rouge_initial] if garder_historique else None

    tour = 0
    while not tous_pareils(couleurs) and tour < max_tours:
        tour += 1
        couleurs = jouer_un_tour(couleurs, memoires, regles, rng, tour,
                                 gains, apparier, taille_memoire)
        if remise_a_zero and tour % remise_a_zero == 0:
            memoires = [[] for _ in range(n_agents)]
        if garder_historique:
            historique.append(part_rouge(couleurs))

    converge = tous_pareils(couleurs)
    return {
        "graine": graine,
        "converge": converge,
        "tours": tour,
        "couleur_finale": couleurs[0] if converge else None,
        "part_rouge_initiale": rouge_initial,
        "part_rouge_finale": part_rouge(couleurs),
        "historique": historique,
        "couleurs_finales": couleurs,
    }
