"""
Modification « Têtus » (étape 3) - partie d'Ethan.

Un têtu ne change jamais de couleur. Le moteur accepte une règle par agent :
il suffit donc de mettre une règle têtue à quelques places de la liste,
sans toucher au moteur.

Deux expériences, avec 5 % de têtus par défaut :
- « têtus au hasard » : leur couleur est celle tirée au premier tour, comme les autres ;
- « têtus rouges » : ils sont tous rouges. Le moteur tire les couleurs de départ
  lui-même, donc un têtu rouge tiré en bleu passe en rouge après le premier tour,
  puis ne bouge plus.

Mémoire de 10 par défaut : avec des têtus, beaucoup de parties vont jusqu'à
max_tours, et avec une mémoire illimitée chaque agent relit toute sa mémoire à
chaque tour, ce qui rend la série beaucoup trop lente. L'étape 2 montre qu'une
mémoire de 10 donne les mêmes conclusions qu'une mémoire illimitée.

Exemples :
    python3 tetus.py
    python3 tetus.py --part 0.10
"""
import argparse
import random

from moteur import jouer_partie, ROUGE
from regles_cours import REGLES_COURS
from regles_nouvelles import REGLES_NOUVELLES
from graphiques import tracer_part_rouge

# Avec des têtus des deux couleurs, « tous pareils » n'arrive jamais : on compte
# aussi les parties où au moins 95 % des agents portent la même couleur à la fin.
SEUIL_PRESQUE = 0.95


def regle_tetu(memoire, couleur, rng):
    """Têtu : garde toujours sa couleur, quoi qu'il ait vu."""
    return couleur


def regle_tetu_rouge(memoire, couleur, rng):
    """Têtu rouge : porte toujours du rouge."""
    return ROUGE


def regles_avec_tetus(regle, regle_des_tetus, n_agents, part_tetus, rng):
    """Liste d'une règle par agent : round(part_tetus x n_agents) têtus
    placés au hasard, et `regle` pour tous les autres."""
    nb_tetus = round(part_tetus * n_agents)
    places_tetus = rng.sample(range(n_agents), nb_tetus)
    regles = []
    for i in range(n_agents):
        if i in places_tetus:
            regles.append(regle_des_tetus)
        else:
            regles.append(regle)
    return regles


def jouer_avec_tetus(regle, regle_des_tetus, graines, part_tetus, n_agents, max_tours,
                     taille_memoire):
    """Joue une partie par graine. Les têtus sont placés avec la graine de la partie,
    donc chaque partie se relance à l'identique."""
    resultats = []
    for graine in graines:
        regles = regles_avec_tetus(regle, regle_des_tetus, n_agents, part_tetus,
                                   random.Random(graine))
        resultats.append(jouer_partie(regles, graine, n_agents=n_agents,
                                      max_tours=max_tours, taille_memoire=taille_memoire,
                                      garder_historique=True))
    return resultats


def afficher_tetus(nom, resultats):
    """Affiche ce qui compte avec des têtus : convergence stricte, presque-consensus,
    et de quel côté penche la population à la fin."""
    converge = 0
    presque = 0
    fin_rouge = 0
    fin_bleu = 0
    for r in resultats:
        if r["converge"]:
            converge += 1
        part = r["part_rouge_finale"]
        if part >= SEUIL_PRESQUE or part <= 1 - SEUIL_PRESQUE:
            presque += 1
        if part > 0.5:
            fin_rouge += 1
        elif part < 0.5:
            fin_bleu += 1
    print(f"  {nom:17s} tous pareils : {converge:3d}   au moins 95 % d'accord : {presque:3d}   "
          f"finit plutôt rouge : {fin_rouge:3d}, plutôt bleu : {fin_bleu:3d}")


def main():
    p = argparse.ArgumentParser(description="Étape 3 : têtus")
    p.add_argument("--part", type=float, default=0.05, help="part de têtus (0.05 = 5 %%)")
    p.add_argument("--graines", type=int, default=200)
    p.add_argument("--n", type=int, default=100)
    p.add_argument("--max-tours", type=int, default=1000)
    p.add_argument("--memoire", type=int, default=10, help="taille de la mémoire (0 = illimitée)")
    a = p.parse_args()

    graines = range(a.graines)
    regles = {}
    regles.update(REGLES_COURS)
    regles.update(REGLES_NOUVELLES)
    experiences = {"têtus au hasard": regle_tetu, "têtus rouges": regle_tetu_rouge}

    print(f"=== Têtus : {a.part:.0%} de têtus, n={a.n}, graines 0..{a.graines - 1}, "
          f"max_tours={a.max_tours}, mémoire={a.memoire or 'illimitée'}, gains pm1")
    for nom_experience in experiences:
        print(f"\n{nom_experience} :")
        resultats_par_regle = {}
        for nom in regles:
            resultats = jouer_avec_tetus(regles[nom], experiences[nom_experience], graines,
                                         a.part, a.n, a.max_tours, a.memoire or None)
            afficher_tetus(nom, resultats)
            resultats_par_regle[nom] = resultats
        nom_fichier = "tetus_" + nom_experience.split()[1] + f"_{round(a.part * 100)}pct.png"
        print(tracer_part_rouge(resultats_par_regle,
                                f"Têtus ({nom_experience}, {a.part:.0%}) : part de rouge",
                                nom_fichier))


if __name__ == "__main__":
    main()
