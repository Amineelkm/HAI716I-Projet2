"""
Graphiques - partie d'Ethan.

Les deux fonctions prennent un dictionnaire {nom de la règle: liste de résultats}
(des résultats de mesures.mesurer(), donc avec l'historique) et enregistrent
un PNG dans partie2/figures/, avec une case par règle :
- tracer_part_rouge : la part de rouge au fil des tours, une courbe par graine ;
- tracer_histogrammes : la distribution des tours avant convergence.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # pas de fenêtre : on enregistre seulement des fichiers
import matplotlib.pyplot as plt

DOSSIER_FIGURES = Path(__file__).resolve().parent / "figures"


def creer_cases(nb_regles):
    """Crée une figure avec une case par règle (2 colonnes au plus)."""
    nb_colonnes = min(nb_regles, 2)
    nb_lignes = (nb_regles + 1) // 2
    figure, cases = plt.subplots(nb_lignes, nb_colonnes, squeeze=False,
                                 figsize=(6 * nb_colonnes, 4 * nb_lignes))
    # On met toutes les cases à la suite pour les parcourir simplement
    liste_cases = []
    for ligne in cases:
        for case in ligne:
            liste_cases.append(case)
    # Une case de trop (nombre impair de règles) : on la cache
    for case in liste_cases[nb_regles:]:
        case.axis("off")
    return figure, liste_cases


def enregistrer(figure, titre, nom_fichier):
    """Ajoute le titre général, enregistre la figure et renvoie son chemin depuis partie2/."""
    DOSSIER_FIGURES.mkdir(exist_ok=True)
    figure.suptitle(titre)
    figure.tight_layout()
    figure.savefig(DOSSIER_FIGURES / nom_fichier, dpi=110)
    plt.close(figure)
    return "figure : figures/" + nom_fichier


def tracer_part_rouge(resultats_par_regle, titre, nom_fichier, nb_courbes=5):
    """Part de rouge au fil des tours, pour les nb_courbes premières graines de chaque règle."""
    figure, cases = creer_cases(len(resultats_par_regle))
    for case, nom in zip(cases, resultats_par_regle):
        for resultat in resultats_par_regle[nom][:nb_courbes]:
            case.plot(resultat["historique"], linewidth=1.2,
                      label=f"graine {resultat['graine']}")
        # La ligne des 50 % : au-dessus, le rouge est majoritaire
        case.axhline(0.5, color="grey", linestyle="--", linewidth=1)
        case.set_ylim(0, 1)
        case.set_title(nom)
        case.set_xlabel("tour")
        case.set_ylabel("part de rouge")
        case.grid(alpha=0.3)
        case.legend(fontsize=7)
    return enregistrer(figure, titre, nom_fichier)


def tracer_histogrammes(resultats_par_regle, titre, nom_fichier):
    """Histogramme des tours avant convergence pour chaque règle.
    Les parties non convergées ne peuvent pas y être : leur nombre est dans le titre de la case."""
    figure, cases = creer_cases(len(resultats_par_regle))
    for case, nom in zip(cases, resultats_par_regle):
        tours = []
        for resultat in resultats_par_regle[nom]:
            if resultat["converge"]:
                tours.append(resultat["tours"])
        non_convergees = len(resultats_par_regle[nom]) - len(tours)
        if tours:
            case.hist(tours, bins=20, color="tab:blue", edgecolor="white")
        else:
            # Rien à dessiner : on le dit plutôt que de laisser la case vide
            case.text(0.5, 0.5, "aucune partie n'a convergé",
                      ha="center", va="center", transform=case.transAxes)
        case.set_title(f"{nom} ({non_convergees} non convergées)")
        case.set_xlabel("tours avant convergence")
        case.set_ylabel("nombre de parties")
        case.grid(alpha=0.3)
    return enregistrer(figure, titre, nom_fichier)
