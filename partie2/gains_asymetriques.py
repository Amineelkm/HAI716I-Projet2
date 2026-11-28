"""
Modification « Gains asymétriques » (étape 3) - partie d'Ethan.

Comme le jeu cinéma / concert du cours 4 (diapos 43-44) : se retrouver ensemble
rapporte 3 à celui qui aime ce choix et 2 à l'autre, se rater rapporte 0.
On enlève 1 partout (2 / 1 / -1) pour qu'un échec coûte -1 comme dans le jeu
de base d'Amine : ajouter la même constante à tous les gains ne change pas
quel choix est le meilleur, donc c'est toujours le même jeu.
Les agents d'indice pair préfèrent le rouge, les impairs le bleu.

Forme imposée par CONTRAT.md : gains(i, ma_couleur, couleur_partenaire) -> nombre
"""
from moteur import ROUGE, BLEU

GAIN_PREFERE = 2   # même couleur, et c'est sa couleur préférée
GAIN_AUTRE = 1     # même couleur, mais pas sa préférée
GAIN_RATE = -1     # couleurs différentes


def couleur_preferee(i):
    """Les agents d'indice pair préfèrent le rouge, les impairs le bleu."""
    if i % 2 == 0:
        return ROUGE
    return BLEU


def gains_asymetriques(i, ma_couleur, couleur_partenaire):
    """Gain de l'agent i pour un tour, selon sa couleur et celle de son partenaire."""
    if ma_couleur != couleur_partenaire:
        return GAIN_RATE
    if ma_couleur == couleur_preferee(i):
        return GAIN_PREFERE
    return GAIN_AUTRE


# --- Lancer la comparaison : python3 gains_asymetriques.py ---

def main():
    """Joue les quatre règles avec les gains de base puis avec les gains asymétriques,
    sur les mêmes graines, et compte les parties qui finissent exactement pareil."""
    import argparse
    from moteur import gains_plus_moins_un
    from regles_cours import REGLES_COURS
    from regles_nouvelles import REGLES_NOUVELLES
    from mesures import mesurer, afficher_mesures
    from graphiques import tracer_part_rouge

    p = argparse.ArgumentParser(description="Étape 3 : gains asymétriques")
    p.add_argument("--graines", type=int, default=200)
    p.add_argument("--n", type=int, default=100)
    p.add_argument("--max-tours", type=int, default=1000)
    a = p.parse_args()

    graines = range(a.graines)
    regles = {}
    regles.update(REGLES_COURS)
    regles.update(REGLES_NOUVELLES)

    resultats_asym = {}
    for nom in regles:
        base = mesurer(regles[nom], graines, n_agents=a.n, max_tours=a.max_tours,
                       gains=gains_plus_moins_un)
        asym = mesurer(regles[nom], graines, n_agents=a.n, max_tours=a.max_tours,
                       gains=gains_asymetriques)
        params = f"n={a.n}, graines 0..{a.graines - 1}, max_tours={a.max_tours}, mémoire illimitée"
        afficher_mesures(nom + " / gains de base", base, params)
        afficher_mesures(nom + " / gains asymétriques", asym, params)
        # Même graine, même nombre de tours et même couleur finale : la partie n'a pas changé
        identiques = 0
        for r_base, r_asym in zip(base, asym):
            if r_base["tours"] == r_asym["tours"] and r_base["couleur_finale"] == r_asym["couleur_finale"]:
                identiques += 1
        print(f"-> {nom} : {identiques} / {a.graines} parties identiques avec les deux gains\n")
        resultats_asym[nom] = asym

    print(tracer_part_rouge(resultats_asym, "Gains asymétriques : part de rouge",
                            "gains_asymetriques_part_rouge.png"))


if __name__ == "__main__":
    main()
