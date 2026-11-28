"""Modification Voisinage (étape 3) - partie d'Amine.

Les agents sont placés sur une grille cote x cote : l'agent i est à la ligne
i // cote, colonne i % cote. Chacun ne peut jouer qu'avec un de ses 4 voisins
(haut, bas, gauche, droite).

Expériences (lancer depuis partie2/) :
    python voisinage.py comparaison             # paires au hasard / grille torique / grille à bords
    python voisinage.py comparaison --memoire 3 # la même chose avec une mémoire de 3
    python voisinage.py grille --graine 0       # dessine la grille finale d'une partie
Options : --graines, --regles, --memoire, --max-tours, --bords, --figures
"""
import argparse

from moteur import ROUGE, jouer_partie, appariement_aleatoire
from experiences import (TOUTES_LES_REGLES, COTE, N_AGENTS, lancer,
                         ajouter_options, lire_regles)


def voisins(i, cote, torique):
    """Liste des indices des 4 voisins de l'agent i.

    Grille torique : les bords se rejoignent (tout le monde a 4 voisins).
    Sinon, les agents du bord ont 2 ou 3 voisins.
    """
    ligne, colonne = divmod(i, cote)
    resultat = []
    for dl, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        l, c = ligne + dl, colonne + dc
        if torique:
            l, c = l % cote, c % cote
        elif not (0 <= l < cote and 0 <= c < cote):
            continue
        resultat.append(l * cote + c)
    return resultat


def appariement_grille(cote, torique=True):
    """Fabrique une fonction apparier(n, rng, tour) conforme au contrat.

    À chaque tour : on parcourt les agents dans un ordre tiré au hasard ;
    un agent encore libre est apparié à un de ses voisins libres, tiré au
    hasard ; s'il n'a plus de voisin libre, il ne joue pas ce tour.
    """
    table_voisins = [voisins(i, cote, torique) for i in range(cote * cote)]

    def apparier(n, rng, tour):
        if n != cote * cote:
            raise ValueError(f"la grille {cote}x{cote} demande {cote * cote} agents, pas {n}")
        libre = [True] * n
        ordre = list(range(n))
        rng.shuffle(ordre)
        paires = []
        for i in ordre:
            if not libre[i]:
                continue
            candidats = [j for j in table_voisins[i] if libre[j]]
            if candidats:
                j = rng.choice(candidats)
                libre[i] = libre[j] = False
                paires.append((i, j))
        return paires

    return apparier


def dessiner_grille(couleurs, cote):
    """Renvoie la grille en texte : R = rouge (#), B = bleu (.)."""
    lignes = []
    for l in range(cote):
        ligne = couleurs[l * cote:(l + 1) * cote]
        lignes.append(" ".join("#" if c == ROUGE else "." for c in ligne))
    return "\n".join(lignes)


# ---------------------------------------------------------------------------
# Expériences
# ---------------------------------------------------------------------------

def exp_comparaison(a):
    """Paires au hasard, grille torique, grille à bords (même mémoire pour tous)."""
    t = a.memoire or None
    configs = [
        ("hasard", lambda g: {"taille_memoire": t, "apparier": appariement_aleatoire}),
        ("grille torique", lambda g: {"taille_memoire": t, "apparier": appariement_grille(COTE, True)}),
        ("grille a bords", lambda g: {"taille_memoire": t, "apparier": appariement_grille(COTE, False)}),
    ]
    lancer(f"voisinage_m{a.memoire}", f"Voisinage (mémoire={t or 'illimitée'})", configs, a)


def exp_grille(a):
    """Dessine la grille au départ de la partie et à la fin (# = rouge, . = bleu)."""
    t = a.memoire or None
    nom_regle = a.regles[0]
    r = jouer_partie(TOUTES_LES_REGLES[nom_regle], a.graine, n_agents=N_AGENTS,
                     max_tours=a.max_tours, taille_memoire=t,
                     apparier=appariement_grille(COTE, not a.bords))
    print(f"=== Grille finale : règle {nom_regle}, graine {a.graine}, mémoire={t or 'illimitée'}, "
          f"{'grille à bords' if a.bords else 'grille torique'}")
    print(dessiner_grille(r["couleurs_finales"], COTE))
    print(f"-> convergée : {r['converge']}, tours : {r['tours']}, "
          f"part de rouge finale : {r['part_rouge_finale']:.2f}")


EXPERIENCES = {"comparaison": exp_comparaison, "grille": exp_grille}


def main():
    p = argparse.ArgumentParser(description="Étape 3 : modification Voisinage")
    p.add_argument("experience", choices=list(EXPERIENCES))
    ajouter_options(p, graines_defaut=20)
    p.add_argument("--memoire", type=int, default=0, help="taille de la mémoire (0 = illimitée)")
    p.add_argument("--graine", type=int, default=0, help="grille : graine de la partie dessinée")
    p.add_argument("--bords", action="store_true", help="grille : grille à bords au lieu de torique")
    a = p.parse_args()
    lire_regles(p, a, "majorite,majorite-recente")
    EXPERIENCES[a.experience](a)


if __name__ == "__main__":
    main()
