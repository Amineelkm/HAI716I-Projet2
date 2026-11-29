"""Graphiques du journal d'Amine (étape 1, Mémoire et Voisinage) - partie d'Amine.

Lit les CSV de resultats/ (produits par etape1.py, memoire.py et voisinage.py)
et enregistre des PNG dans figures/. L'escalier et la grille sont recalculés
(quelques secondes), car ils n'ont pas de CSV.

    python figures_amine.py

À lancer après :
    python etape1.py --graines 200
    python memoire.py taille
    python voisinage.py comparaison
    python voisinage.py comparaison --memoire 3
"""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # pas de fenêtre : on enregistre seulement des fichiers
import matplotlib.pyplot as plt

from moteur import jouer_partie, ROUGE
from regles_cours import majorite_simple
from voisinage import appariement_grille

DOSSIER = Path(__file__).resolve().parent
RESULTATS = DOSSIER / "resultats"
FIGURES = DOSSIER / "figures"

# Couleurs : une par série, toujours dans le même ordre ; texte et axes en gris
BLEU_SERIE = "#257de0"
ORANGE_SERIE = "#f47230"
TEXTE = "#191919"
TEXTE_2 = "#666666"
GRILLE = "#e6e6e6"
# Pour la grille, les couleurs du jeu lui-même
ROUGE_JEU = "#ec4647"
BLEU_JEU = "#257de0"

plt.rcParams.update({
    "font.size": 10, "axes.edgecolor": TEXTE_2, "axes.labelcolor": TEXTE,
    "xtick.color": TEXTE_2, "ytick.color": TEXTE_2, "axes.titlesize": 12,
    "axes.titleweight": "bold", "axes.spines.top": False, "axes.spines.right": False,
})


def lire_csv(nom):
    """Lit resultats/<nom> et renvoie une liste de dictionnaires."""
    with open(RESULTATS / nom, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def nombre(texte):
    """'23.0' -> 23.0 ; '-' (aucune partie convergée) -> None."""
    return None if texte in ("-", "") else float(texte)


def convergees(texte):
    """'19/20' -> 19."""
    return int(texte.split("/")[0])


def preparer(titre, xlabel, ylabel):
    """Crée une figure avec une grille discrète."""
    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.set_title(titre, loc="left", color=TEXTE)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid(axis="y", color=GRILLE, linewidth=0.8)
    ax.set_axisbelow(True)
    return fig, ax


def enregistrer(fig, nom):
    """Enregistre la figure dans figures/ et affiche son chemin."""
    FIGURES.mkdir(exist_ok=True)
    fig.tight_layout()
    fig.savefig(FIGURES / nom, dpi=130, facecolor="white")
    plt.close(fig)
    print("figure : figures/" + nom)


def courbe_par_config(lignes, regles, titre, xlabel, nom_fichier, prefixe):
    """Tours moyens selon la configuration, une courbe par règle.

    Les configurations où aucune partie ne converge sont marquées « bloqué »."""
    fig, ax = preparer(titre, xlabel, "tours avant convergence (moyenne)")
    configs = [l["config"] for l in lignes if l["regle"] == regles[0][0]]
    etiquettes = [c.replace(prefixe, "").replace("illimitee", "illimitée") for c in configs]
    x = range(len(configs))
    bloques = {}  # position -> règles qui ne convergent jamais
    for (nom, legende), couleur in zip(regles, (BLEU_SERIE, ORANGE_SERIE)):
        y = [nombre(l["tours_moyen"]) for l in lignes if l["regle"] == nom]
        points = [(i, v) for i, v in zip(x, y) if v is not None]
        ax.plot([p[0] for p in points], [p[1] for p in points], color=couleur,
                linewidth=2, marker="o", markersize=7, label=legende,
                markeredgecolor="white", markeredgewidth=1.5)
        for i, v in zip(x, y):
            if v is None:
                bloques.setdefault(i, []).append(legende.split(" (")[0])
    for i, noms in bloques.items():
        texte = "les deux" if len(noms) == len(regles) else noms[0].split()[-1] + " seule"
        ax.annotate(f"bloqué\n0/200\n({texte})", (i, 1), ha="center", va="bottom",
                    color=TEXTE_2, fontsize=8.5)
    ax.set_xticks(list(x))
    ax.set_xticklabels(etiquettes)
    ax.set_xlim(-0.7, len(configs) - 0.3)
    ax.set_ylim(bottom=0)
    ax.legend(frameon=False, loc="lower right")
    enregistrer(fig, nom_fichier)


def figure_etape1():
    """Étape 1 : la part de rouge au départ décide de la couleur gagnante."""
    lignes = lire_csv("etape1_majorite_m0_pm1.csv")
    fig, ax = preparer("Étape 1 : la majorité du départ l'emporte (majorité, 200 parties)",
                       "part de rouge au départ", "tours avant convergence")
    for couleur_finale, couleur, legende in ((ROUGE, ROUGE_JEU, "le rouge gagne"),
                                             ("B", BLEU_JEU, "le bleu gagne")):
        pts = [l for l in lignes if l["couleur_finale"] == couleur_finale]
        ax.scatter([float(l["part_rouge_initiale"]) for l in pts],
                   [int(l["tours"]) for l in pts], s=36, color=couleur, alpha=0.75,
                   edgecolors="white", linewidths=0.8, label=legende)
    ax.axvline(0.5, color=TEXTE_2, linestyle="--", linewidth=1)
    ax.legend(frameon=False, loc="upper right")
    enregistrer(fig, "amine_etape1_depart.png")


def figure_escalier(graines=range(200)):
    """Changements de la part de rouge aux tours impairs / pairs, selon la mémoire."""
    tailles = [2, 3, 10, None]
    impairs, pairs = [], []
    for t in tailles:
        i_nb = p_nb = 0
        for g in graines:
            h = jouer_partie(majorite_simple, g, taille_memoire=t, garder_historique=True)["historique"]
            for tour in range(1, len(h)):
                if h[tour] != h[tour - 1]:
                    if tour % 2:
                        i_nb += 1
                    else:
                        p_nb += 1
        impairs.append(i_nb)
        pairs.append(p_nb)
    fig, ax = preparer("L'escalier n'existe qu'en mémoire illimitée (majorité, 200 parties)",
                       "taille de la mémoire", "tours où la part de rouge change")
    x = range(len(tailles))
    largeur = 0.38
    ax.bar([i - largeur / 2 - 0.01 for i in x], impairs, largeur, color=BLEU_SERIE, label="tours impairs")
    ax.bar([i + largeur / 2 + 0.01 for i in x], pairs, largeur, color=ORANGE_SERIE, label="tours pairs")
    ax.set_xticks(list(x))
    ax.set_xticklabels([str(t) if t else "illimitée" for t in tailles])
    ax.annotate("0", (len(tailles) - 1 + largeur / 2, 0), xytext=(0, 4),
                textcoords="offset points", ha="center", color=TEXTE)
    ax.legend(frameon=False)
    enregistrer(fig, "amine_escalier.png")


def figure_voisinage():
    """Parties convergées : hasard / grilles, mémoire illimitée contre mémoire 3."""
    m0 = [l for l in lire_csv("etape3_voisinage_m0.csv") if l["regle"] == "majorite"]
    m3 = [l for l in lire_csv("etape3_voisinage_m3.csv") if l["regle"] == "majorite"]
    fig, ax = preparer("Voisinage : une mémoire courte débloque la grille (majorité, 20 parties)",
                       "", "parties convergées (sur 20)")
    x = range(len(m0))
    largeur = 0.38
    b1 = ax.bar([i - largeur / 2 - 0.01 for i in x], [convergees(l["convergees"]) for l in m0],
                largeur, color=BLEU_SERIE, label="mémoire illimitée")
    b2 = ax.bar([i + largeur / 2 + 0.01 for i in x], [convergees(l["convergees"]) for l in m3],
                largeur, color=ORANGE_SERIE, label="mémoire 3")
    for barres in (b1, b2):
        ax.bar_label(barres, padding=3, color=TEXTE)
    ax.set_xticks(list(x))
    ax.set_xticklabels([l["config"].replace("a bords", "à bords") for l in m0])
    ax.set_ylim(0, 25)
    ax.legend(frameon=False, loc="upper center", ncol=2)
    enregistrer(fig, "amine_voisinage.png")


def figure_grille(graine=0):
    """La grille finale d'une partie en couleurs : les quartiers figés."""
    r = jouer_partie(majorite_simple, graine, apparier=appariement_grille(10, True))
    valeurs = [[1 if c == ROUGE else 0 for c in r["couleurs_finales"][l * 10:(l + 1) * 10]]
               for l in range(10)]
    fig, ax = plt.subplots(figsize=(4.6, 4.9))
    carte = matplotlib.colors.ListedColormap([BLEU_JEU, ROUGE_JEU])
    ax.imshow(valeurs, cmap=carte, vmin=0, vmax=1)
    ax.set_xticks([i - 0.5 for i in range(11)], minor=True)
    ax.set_yticks([i - 0.5 for i in range(11)], minor=True)
    ax.grid(which="minor", color="white", linewidth=2)
    ax.tick_params(which="both", length=0, labelbottom=False, labelleft=False)
    for cote in ax.spines.values():
        cote.set_visible(False)
    ax.set_title(f"Grille torique après {r['tours']} tours\n(majorité, mémoire illimitée, graine {graine})",
                 color=TEXTE, fontsize=11)
    enregistrer(fig, "amine_grille.png")


def main():
    figure_etape1()
    courbe_par_config(lire_csv("etape3_memoire.csv"),
                      [("majorite", "majorité (= HCR)"), ("majorite-recente", "majorité récente")],
                      "Mémoire : plus courte = plus rapide, sauf la mémoire 1",
                      "taille de la mémoire", "amine_memoire_taille.png", "memoire=")
    figure_escalier()
    figure_voisinage()
    figure_grille()


if __name__ == "__main__":
    main()
