"""Outils communs aux expériences de l'étape 3 (Mémoire et Voisinage) - partie d'Amine.

Lancer une série de parties par configuration, afficher un tableau lisible en
capture d'écran, l'enregistrer en CSV, et tracer les graphiques d'Ethan.
"""
import csv
import os

from moteur import jouer_partie
from regles_cours import REGLES_COURS
from regles_nouvelles import REGLES_NOUVELLES
from etape1 import resumer

TOUTES_LES_REGLES = {**REGLES_COURS, **REGLES_NOUVELLES}
COTE = 10            # grille 10 x 10 = 100 agents, comme aux étapes 1 et 2
N_AGENTS = COTE * COTE


def ligne(config, nom_regle, res):
    """Une ligne de tableau (dictionnaire) à partir du résumé de etape1.resumer()."""
    return {
        "config": config,
        "regle": nom_regle,
        "convergees": f"{res['convergees']}/{res['parties']}",
        "tours_moyen": f"{res['tours_moyen']:.1f}" if res["tours_moyen"] is not None else "-",
        "tours_median": res["tours_median"] if res["tours_median"] is not None else "-",
        "tours_max": res["tours_max"] if res["tours_max"] is not None else "-",
        "pct_rouge": (f"{100 * res['victoires_rouge'] / res['convergees']:.0f} %"
                      if res["convergees"] else "-"),
    }


def afficher_tableau(titre, lignes):
    """Affiche un tableau aligné, lisible en capture d'écran."""
    colonnes = ["config", "regle", "convergees", "tours_moyen", "tours_median", "tours_max", "pct_rouge"]
    largeurs = {c: max(len(c), *(len(str(l[c])) for l in lignes)) for c in colonnes}
    print(f"=== {titre}")
    print(" | ".join(c.ljust(largeurs[c]) for c in colonnes))
    print("-+-".join("-" * largeurs[c] for c in colonnes))
    for l in lignes:
        print(" | ".join(str(l[c]).ljust(largeurs[c]) for c in colonnes))
    print()


def ecrire_csv(nom, lignes):
    """Enregistre le tableau dans resultats/etape3_<nom>.csv."""
    os.makedirs("resultats", exist_ok=True)
    chemin = f"resultats/etape3_{nom}.csv"
    with open(chemin, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(lignes[0]))
        w.writeheader()
        w.writerows(lignes)
    print(f"tableau enregistré : {chemin}")


def figures(nom, resultats_par_config, titre):
    """Trace les graphiques d'Ethan (une case par configuration)."""
    from graphiques import tracer_part_rouge, tracer_histogrammes
    print(tracer_part_rouge(resultats_par_config, titre, f"etape3_{nom}_part_rouge.png"))
    print(tracer_histogrammes(resultats_par_config, titre, f"etape3_{nom}_histogrammes.png"))


def lancer(nom_exp, titre, configs, a):
    """Lance chaque configuration pour chaque règle, affiche, enregistre.

    configs : liste de (nom de la config, fonction graine -> paramètres du moteur).
    """
    graines = range(a.graine_depart, a.graine_depart + a.graines)
    lignes = []
    for nom_regle in a.regles:
        par_config = {}
        for nom_config, params_de in configs:
            resultats = [jouer_partie(TOUTES_LES_REGLES[nom_regle], g, n_agents=N_AGENTS,
                                      max_tours=a.max_tours, garder_historique=a.figures,
                                      **params_de(g))
                         for g in graines]
            lignes.append(ligne(nom_config, nom_regle, resumer(resultats)))
            par_config[nom_config] = resultats
            print(f"  fait : {nom_regle} / {nom_config}", flush=True)
        if a.figures:
            figures(f"{nom_exp}_{nom_regle}", par_config, f"{titre} - {nom_regle}")
    params = (f"n={N_AGENTS}, graines {graines.start}..{graines.stop - 1}, "
              f"max_tours={a.max_tours}, gains=pm1")
    afficher_tableau(f"{titre} ({params})", lignes)
    ecrire_csv(nom_exp, lignes)


def ajouter_options(p, graines_defaut):
    """Ajoute au parseur les options communes à toutes les expériences."""
    p.add_argument("--graines", type=int, default=graines_defaut, help="nombre de parties")
    p.add_argument("--graine-depart", type=int, default=0)
    p.add_argument("--regles", default=None,
                   help="liste séparée par des virgules, parmi : " + ", ".join(TOUTES_LES_REGLES))
    p.add_argument("--max-tours", type=int, default=1000)
    p.add_argument("--figures", action="store_true", help="tracer les graphiques (matplotlib)")


def lire_regles(p, a, defaut):
    """Transforme --regles en liste de noms et vérifie qu'ils existent."""
    a.regles = (a.regles or defaut).split(",")
    for nom in a.regles:
        if nom not in TOUTES_LES_REGLES:
            p.error(f"règle inconnue : {nom}")
