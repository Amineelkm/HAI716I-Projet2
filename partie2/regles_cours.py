"""Règles de mise à jour du cours 5 (HAI716I, sujet B).

Responsable : Amine. Forme imposée par CONTRAT.md :
    regle(memoire, couleur, rng) -> nouvelle couleur
"""
from moteur import ROUGE, BLEU, autre


def majorite_simple(memoire, couleur, rng):
    """Prend la couleur la plus souvent vue chez ses partenaires.

    En cas d'égalité (ou de mémoire vide), garde sa couleur actuelle.
    """
    nb_rouge = sum(1 for obs in memoire if obs.couleur_partenaire == ROUGE)
    nb_bleu = len(memoire) - nb_rouge
    if nb_rouge > nb_bleu:
        return ROUGE
    if nb_bleu > nb_rouge:
        return BLEU
    return couleur


def plus_forte_recompense_cumulee(memoire, couleur, rng):
    """Prend la couleur qui a rapporté le plus au total dans la mémoire.

    Change seulement si l'autre couleur a rapporté strictement plus.
    """
    total = {ROUGE: 0, BLEU: 0}
    for obs in memoire:
        total[obs.ma_couleur] += obs.gain
    if total[autre(couleur)] > total[couleur]:
        return autre(couleur)
    return couleur


REGLES_COURS = {
    "majorite": majorite_simple,
    "hcr": plus_forte_recompense_cumulee,
}
