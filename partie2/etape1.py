"""Étape 1 : mesures multi-graines sur les règles du cours.

Exemples :
    python etape1.py --regle hcr --graines 200
    python etape1.py --regle majorite --graines 200 --memoire 10
    python etape1.py --regle hcr --trace 3
"""
import argparse
import csv
import os
import statistics

from moteur import jouer_partie, gains_plus_moins_un, gains_zero_un, ROUGE, BLEU
from regles_cours import REGLES_COURS

GAINS = {"pm1": gains_plus_moins_un, "01": gains_zero_un}


def lancer_serie(regle, graines, n_agents, max_tours, taille_memoire, gains):
    """Joue une partie par graine et renvoie la liste des résultats."""
    return [jouer_partie(regle, g, n_agents=n_agents, max_tours=max_tours,
                         taille_memoire=taille_memoire, gains=gains)
            for g in graines]


def resumer(resultats):
    """Calcule les mesures demandées à partir d'une liste de résultats."""
    conv = [r for r in resultats if r["converge"]]
    tours = [r["tours"] for r in conv]
    rouges = sum(1 for r in conv if r["couleur_finale"] == ROUGE)
    # La couleur gagnante était-elle majoritaire au départ ?
    avec_majo = [r for r in conv if r["part_rouge_initiale"] != 0.5]
    majo_gagne = sum(1 for r in avec_majo
                     if (r["part_rouge_initiale"] > 0.5) == (r["couleur_finale"] == ROUGE))
    return {
        "parties": len(resultats),
        "convergees": len(conv),
        "non_convergees": len(resultats) - len(conv),
        "tours_moyen": statistics.mean(tours) if tours else None,
        "tours_median": statistics.median(tours) if tours else None,
        "tours_max": max(tours) if tours else None,
        "victoires_rouge": rouges,
        "victoires_bleu": len(conv) - rouges,
        "majorite_initiale_gagne": majo_gagne,
        "parties_avec_majorite_initiale": len(avec_majo),
    }


def afficher(nom, res, params):
    """Affiche le résumé de façon lisible (pour les captures du journal)."""
    print(f"=== Règle : {nom} | {params}")
    print(f"Parties : {res['parties']}  convergées : {res['convergees']}  "
          f"non convergées : {res['non_convergees']}")
    if res["convergees"]:
        print(f"Tours avant convergence : moyenne {res['tours_moyen']:.1f}, "
              f"médiane {res['tours_median']}, max {res['tours_max']}")
        print(f"Couleur gagnante : rouge {res['victoires_rouge']}, "
              f"bleu {res['victoires_bleu']} "
              f"({100 * res['victoires_rouge'] / res['convergees']:.1f} % rouge)")
        if res["parties_avec_majorite_initiale"]:
            print(f"La couleur majoritaire au départ gagne : "
                  f"{res['majorite_initiale_gagne']} / {res['parties_avec_majorite_initiale']}")
    print()


def ecrire_csv(chemin, resultats):
    """Enregistre une ligne par partie (réutilisable pour les graphiques)."""
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    champs = ["graine", "converge", "tours", "couleur_finale",
              "part_rouge_initiale", "part_rouge_finale"]
    with open(chemin, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=champs, extrasaction="ignore")
        w.writeheader()
        w.writerows(resultats)


def tracer_une_partie(regle, graine, n_agents, max_tours, taille_memoire, gains):
    """Affiche la part de rouge tour par tour pour une seule graine."""
    r = jouer_partie(regle, graine, n_agents=n_agents, max_tours=max_tours,
                     taille_memoire=taille_memoire, gains=gains,
                     garder_historique=True)
    for t, p in enumerate(r["historique"]):
        print(f"tour {t:4d} | rouge {p:5.2f} | " + "#" * round(p * 50))
    print(f"-> convergée : {r['converge']}, tours : {r['tours']}, "
          f"couleur finale : {r['couleur_finale']}")


def main():
    p = argparse.ArgumentParser(description="Étape 1 du jeu du tee-shirt")
    p.add_argument("--regle", choices=list(REGLES_COURS) + ["toutes"], default="toutes")
    p.add_argument("--graines", type=int, default=200, help="nombre de parties")
    p.add_argument("--graine-depart", type=int, default=0)
    p.add_argument("--n", type=int, default=100, help="nombre d'agents")
    p.add_argument("--max-tours", type=int, default=1000)
    p.add_argument("--memoire", type=int, default=0, help="taille de la mémoire (0 = illimitée)")
    p.add_argument("--gains", choices=list(GAINS), default="pm1")
    p.add_argument("--trace", type=int, default=None, help="graine à suivre tour par tour")
    a = p.parse_args()

    taille_memoire = a.memoire or None
    gains = GAINS[a.gains]
    noms = list(REGLES_COURS) if a.regle == "toutes" else [a.regle]

    if a.trace is not None:
        for nom in noms:
            print(f"=== Trace, règle {nom}, graine {a.trace}")
            tracer_une_partie(REGLES_COURS[nom], a.trace, a.n, a.max_tours,
                              taille_memoire, gains)
        return

    graines = range(a.graine_depart, a.graine_depart + a.graines)
    params = (f"n={a.n}, graines {graines.start}..{graines.stop - 1}, "
              f"max_tours={a.max_tours}, mémoire={a.memoire or 'illimitée'}, gains={a.gains}")
    for nom in noms:
        resultats = lancer_serie(REGLES_COURS[nom], graines, a.n, a.max_tours,
                                 taille_memoire, gains)
        afficher(nom, resumer(resultats), params)
        ecrire_csv(f"resultats/etape1_{nom}_m{a.memoire}_{a.gains}.csv", resultats)


if __name__ == "__main__":
    main()
