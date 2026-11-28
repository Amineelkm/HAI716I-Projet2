"""
Nouvelles règles de mise à jour (étape 2) - partie d'Ethan.

Forme imposée par CONTRAT.md : regle(memoire, couleur, rng) -> nouvelle couleur
- memoire : liste d'Observation(ma_couleur, couleur_partenaire, gain), de la plus ancienne à la plus récente ;
- couleur : la couleur que l'agent porte en ce moment ;
- rng : un random.Random. Les deux règles ci-dessous n'en ont pas besoin.

Choix commun aux deux règles : mémoire vide ou égalité -> l'agent garde sa couleur.
"""
from moteur import ROUGE, BLEU, autre


def gagne_garde_perdu_change(memoire, couleur, rng):
    """Gagné-je-garde / perdu-je-change : si le dernier tour a rapporté quelque
    chose, l'agent garde sa couleur ; sinon, il change.
    C'est PAVLOV de la partie 1, transposé aux tee-shirts."""
    if not memoire:
        return couleur
    dernier_gain = memoire[-1].gain
    # « Gagné » = un gain positif, pour que ça marche aussi avec les gains asymétriques
    if dernier_gain > 0:
        return couleur
    return autre(couleur)


def majorite_ponderee_recente(memoire, couleur, rng):
    """Majorité pondérée vers le récent : chaque couleur vue reçoit un poids,
    1 pour l'observation la plus ancienne, 2 pour la suivante, ..., len(memoire)
    pour la plus récente. L'agent prend la couleur qui a le plus de poids."""
    poids_rouge = 0
    poids_bleu = 0
    poids = 1
    for obs in memoire:
        if obs.couleur_partenaire == ROUGE:
            poids_rouge += poids
        else:
            poids_bleu += poids
        poids += 1
    if poids_rouge > poids_bleu:
        return ROUGE
    if poids_bleu > poids_rouge:
        return BLEU
    # Égalité (ou mémoire vide) : rien ne pousse à changer
    return couleur


REGLES_NOUVELLES = {
    "gagne-garde": gagne_garde_perdu_change,
    "majorite-recente": majorite_ponderee_recente,
}
