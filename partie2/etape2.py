"""
Étape 2 : comparer les deux règles du cours et mes deux nouvelles règles - partie d'Ethan.

Mêmes paramètres par défaut que etape1.py, pour que les chiffres se comparent.
Exemples :
    python3 etape2.py
    python3 etape2.py --gains 01
    python3 etape2.py --memoire 10
"""
import argparse

from moteur import gains_plus_moins_un, gains_zero_un
from regles_cours import REGLES_COURS
from regles_nouvelles import REGLES_NOUVELLES
from mesures import mesurer, afficher_mesures
from graphiques import tracer_part_rouge, tracer_histogrammes

GAINS = {"pm1": gains_plus_moins_un, "01": gains_zero_un}


def main():
    p = argparse.ArgumentParser(description="Étape 2 : comparaison des quatre règles")
    p.add_argument("--graines", type=int, default=200, help="nombre de parties par règle")
    p.add_argument("--graine-depart", type=int, default=0)
    p.add_argument("--n", type=int, default=100, help="nombre d'agents")
    p.add_argument("--max-tours", type=int, default=1000)
    p.add_argument("--memoire", type=int, default=0, help="taille de la mémoire (0 = illimitée)")
    p.add_argument("--gains", choices=list(GAINS), default="pm1")
    a = p.parse_args()

    graines = range(a.graine_depart, a.graine_depart + a.graines)
    params = (f"n={a.n}, graines {graines.start}..{graines.stop - 1}, "
              f"max_tours={a.max_tours}, mémoire={a.memoire or 'illimitée'}, gains={a.gains}")

    # Les deux règles du cours d'abord, puis les deux nouvelles
    regles = {}
    regles.update(REGLES_COURS)
    regles.update(REGLES_NOUVELLES)

    resultats_par_regle = {}
    for nom in regles:
        resultats = mesurer(regles[nom], graines, n_agents=a.n, max_tours=a.max_tours,
                            taille_memoire=a.memoire or None, gains=GAINS[a.gains])
        afficher_mesures(nom, resultats, params)
        resultats_par_regle[nom] = resultats

    suffixe = f"m{a.memoire}_{a.gains}"
    print(tracer_part_rouge(resultats_par_regle, f"Étape 2 : part de rouge ({params})",
                            f"etape2_part_rouge_{suffixe}.png"))
    print(tracer_histogrammes(resultats_par_regle, f"Étape 2 : tours avant convergence ({params})",
                              f"etape2_histogrammes_{suffixe}.png"))


if __name__ == "__main__":
    main()
