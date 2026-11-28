"""Modification Mémoire (étape 3) - partie d'Amine.

Une expérience par commande (lancer depuis partie2/) :
    python memoire.py taille      # tailles de mémoire 1, 2, 3, 5, 10, 50, illimitée
    python memoire.py remise      # mémoire effacée tous les 5, 10, 20, 50 tours
    python memoire.py mixte       # chaque agent a sa propre taille, tirée entre 1 et 20
    python memoire.py escalier    # changements aux tours pairs / impairs selon la mémoire
Options : --graines, --regles, --max-tours, --memoire-max, --figures
"""
import argparse
import random

from moteur import jouer_partie
from experiences import (TOUTES_LES_REGLES, N_AGENTS, lancer,
                         ajouter_options, lire_regles)


def exp_taille(a):
    """Taille de mémoire identique pour tous, de 1 à illimitée."""
    tailles = [1, 2, 3, 5, 10, 50, None]
    configs = [(f"memoire={t or 'illimitee'}", lambda g, t=t: {"taille_memoire": t}) for t in tailles]
    lancer("memoire", "Mémoire : taille", configs, a)


def exp_remise(a):
    """Mémoire (illimitée) effacée tous les k tours."""
    periodes = [5, 10, 20, 50, None]
    configs = [(f"remise={k or 'jamais'}", lambda g, k=k: {"remise_a_zero": k}) for k in periodes]
    lancer("remise", "Mémoire : remise à zéro", configs, a)


def tailles_mixtes(graine, maxi):
    """Une taille de mémoire par agent, tirée entre 1 et maxi.

    Tirage séparé (graine + 1 000 000) pour ne pas décaler le hasard du jeu."""
    rng = random.Random(graine + 1_000_000)
    return [rng.randint(1, maxi) for _ in range(N_AGENTS)]


def exp_mixte(a):
    """Tailles différentes selon les agents, comparées à des tailles uniformes."""
    configs = [
        ("memoire=10 pour tous", lambda g: {"taille_memoire": 10}),
        (f"memoire mixte 1..{a.memoire_max}", lambda g: {"taille_memoire": tailles_mixtes(g, a.memoire_max)}),
    ]
    lancer("mixte", "Mémoire : tailles différentes selon les agents", configs, a)


def exp_escalier(a):
    """Compte les tours où la part de rouge change, tours pairs / impairs."""
    graines = range(a.graine_depart, a.graine_depart + a.graines)
    print(f"=== Escalier : changements de la part de rouge (graines {graines.start}..{graines.stop - 1})")
    print("regle | memoire | tours impairs | tours pairs")
    for nom_regle in a.regles:
        for t in [1, 2, 3, 10, None]:
            impairs = pairs = 0
            for g in graines:
                h = jouer_partie(TOUTES_LES_REGLES[nom_regle], g, n_agents=N_AGENTS,
                                 max_tours=a.max_tours, taille_memoire=t,
                                 garder_historique=True)["historique"]
                for tour in range(1, len(h)):
                    if h[tour] != h[tour - 1]:
                        if tour % 2:
                            impairs += 1
                        else:
                            pairs += 1
            print(f"{nom_regle} | {t or 'illimitee'} | {impairs} | {pairs}")
    print()


EXPERIENCES = {"taille": exp_taille, "remise": exp_remise,
               "mixte": exp_mixte, "escalier": exp_escalier}


def main():
    p = argparse.ArgumentParser(description="Étape 3 : modification Mémoire")
    p.add_argument("experience", choices=list(EXPERIENCES))
    ajouter_options(p, graines_defaut=200)
    p.add_argument("--memoire-max", type=int, default=20, help="mixte : taille maximale")
    a = p.parse_args()
    lire_regles(p, a, ",".join(TOUTES_LES_REGLES))
    EXPERIENCES[a.experience](a)


if __name__ == "__main__":
    main()
