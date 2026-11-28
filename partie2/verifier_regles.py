"""
Vérifications de mes règles sur de fausses mémoires dont on connaît la réponse.
À lancer depuis partie2/ : python3 verifier_regles.py

Une mémoire est une liste d'Observation(ma_couleur, couleur_partenaire, gain),
de la plus ancienne à la plus récente (voir CONTRAT.md).
"""

import itertools
import random
import sys

from moteur import Observation, ROUGE, BLEU, autre
from regles_cours import majorite_simple, plus_forte_recompense_cumulee
from regles_nouvelles import gagne_garde_perdu_change, majorite_ponderee_recente
from tetus import regle_tetu, regle_tetu_rouge, regles_avec_tetus
from gains_asymetriques import gains_asymetriques

RNG = random.Random(0)  # demandé par l'interface, mais aucune de ces règles ne tire au hasard
echecs = 0


def verifier_cas(description, obtenu, attendu):
    """Affiche OK ou ÉCHEC pour un cas, et compte les échecs."""
    global echecs
    if obtenu == attendu:
        print(f"OK     {description}")
    else:
        print(f"ÉCHEC  {description} : obtenu {obtenu!r}, attendu {attendu!r}")
        echecs += 1


def obs(ma_couleur, couleur_partenaire, gain):
    """Raccourci pour écrire une Observation dans les tests."""
    return Observation(ma_couleur, couleur_partenaire, gain)


def memoire_vue(couleurs_vues, ma_couleur='R'):
    """Fausse mémoire avec les gains de base : +1 si même couleur, -1 sinon."""
    memoire = []
    for vue in couleurs_vues:
        gain = 1 if vue == ma_couleur else -1
        memoire.append(obs(ma_couleur, vue, gain))
    return memoire


def verifier_gagne_garde():
    """Cas de gagné-je-garde / perdu-je-change."""
    print("--- Gagné-je-garde / perdu-je-change ---")
    g = gagne_garde_perdu_change
    verifier_cas("mémoire vide : garde R", g([], 'R', RNG), 'R')
    verifier_cas("mémoire vide : garde B", g([], 'B', RNG), 'B')
    verifier_cas("dernier tour gagné en R : garde R", g([obs('R', 'R', 1)], 'R', RNG), 'R')
    verifier_cas("dernier tour perdu en R : passe en B", g([obs('R', 'B', -1)], 'R', RNG), 'B')
    verifier_cas("dernier tour perdu en B : passe en R", g([obs('B', 'R', -1)], 'B', RNG), 'R')
    verifier_cas("trois défaites puis une victoire : seul le dernier tour compte, garde R",
                 g([obs('R', 'B', -1)] * 3 + [obs('R', 'R', 1)], 'R', RNG), 'R')
    verifier_cas("trois victoires puis une défaite : passe en B",
                 g([obs('R', 'R', 1)] * 3 + [obs('R', 'B', -1)], 'R', RNG), 'B')
    verifier_cas("gain de 2 (gains asymétriques) : compte comme gagné, garde B",
                 g([obs('B', 'B', 2)], 'B', RNG), 'B')
    # Une paire rouge / bleu perd : les deux changent, donc les couleurs s'échangent
    rouge_apres = g([obs('R', 'B', -1)], 'R', RNG)
    bleu_apres = g([obs('B', 'R', -1)], 'B', RNG)
    verifier_cas("paire R / B qui perd : les deux changent, il reste un R et un B",
                 sorted([rouge_apres, bleu_apres]), ['B', 'R'])


def verifier_majorite_recente():
    """Cas de la majorité pondérée vers le récent."""
    print("\n--- Majorité pondérée vers le récent ---")
    m = majorite_ponderee_recente
    verifier_cas("mémoire vide : garde R", m([], 'R', RNG), 'R')
    verifier_cas("mémoire vide : garde B", m([], 'B', RNG), 'B')
    verifier_cas("une seule observation B : passe en B", m(memoire_vue(['B']), 'R', RNG), 'B')
    verifier_cas("vus R R R B B : poids R 1+2+3=6, B 4+5=9 -> B (la majorité simple dirait R)",
                 m(memoire_vue(['R', 'R', 'R', 'B', 'B']), 'R', RNG), 'B')
    verifier_cas("vus B R R R : poids R 2+3+4=9, B 1 -> R",
                 m(memoire_vue(['B', 'R', 'R', 'R']), 'B', RNG), 'R')
    verifier_cas("vus R R B : égalité 1+2 = 3, garde R",
                 m(memoire_vue(['R', 'R', 'B']), 'R', RNG), 'R')
    verifier_cas("vus R R B : égalité 1+2 = 3, garde B",
                 m(memoire_vue(['R', 'R', 'B'], 'B'), 'B', RNG), 'B')
    verifier_cas("les gains ne comptent pas : mêmes couleurs vues, gains 0, même réponse",
                 m([obs('R', 'R', 0), obs('R', 'R', 0), obs('R', 'B', 0)], 'B', RNG), 'B')

    # Mémoire pleine de 10 : poids total 1+2+...+10 = 55, impair, donc jamais d'égalité.
    # On teste les 2^10 = 1024 suites de couleurs vues possibles.
    egalites = 0
    for vues in itertools.product(['R', 'B'], repeat=10):
        if m(memoire_vue(vues), 'R', RNG) != m(memoire_vue(vues), 'B', RNG):
            egalites += 1
    verifier_cas("mémoire pleine (10) : aucune égalité sur les 1024 mémoires possibles",
                 egalites, 0)


def verifier_tetus():
    """Cas de la règle têtue et de la construction de la liste des règles."""
    print("\n--- Têtus ---")
    verifier_cas("têtu R après 10 défaites : garde R",
                 regle_tetu([obs('R', 'B', -1)] * 10, 'R', RNG), 'R')
    verifier_cas("têtu B, mémoire vide : garde B", regle_tetu([], 'B', RNG), 'B')
    verifier_cas("têtu B qui n'a vu que du R : garde B",
                 regle_tetu(memoire_vue(['R'] * 10, 'B'), 'B', RNG), 'B')

    verifier_cas("têtu rouge porté en B au départ : passe en R", regle_tetu_rouge([], 'B', RNG), 'R')
    verifier_cas("têtu rouge en R qui n'a vu que du B : garde R",
                 regle_tetu_rouge(memoire_vue(['B'] * 10), 'R', RNG), 'R')

    regles = regles_avec_tetus(majorite_ponderee_recente, regle_tetu, 100, 0.05, random.Random(1))
    verifier_cas("100 agents, 5 % de têtus : 100 règles", len(regles), 100)
    verifier_cas("100 agents, 5 % de têtus : 5 têtus", regles.count(regle_tetu), 5)
    verifier_cas("100 agents, 5 % de têtus : 95 suivent la règle donnée",
                 regles.count(majorite_ponderee_recente), 95)
    sans_tetus = regles_avec_tetus(majorite_ponderee_recente, regle_tetu, 100, 0, random.Random(1))
    verifier_cas("part 0 : aucun têtu", sans_tetus.count(regle_tetu), 0)
    que_des_tetus = regles_avec_tetus(majorite_ponderee_recente, regle_tetu, 100, 1, random.Random(1))
    verifier_cas("part 1 : que des têtus", que_des_tetus.count(regle_tetu), 100)
    autres = regles_avec_tetus(majorite_ponderee_recente, regle_tetu, 100, 0.05, random.Random(1))
    verifier_cas("même graine : têtus aux mêmes places (reproductible)", autres, regles)


def verifier_gains():
    """Cas de la fonction de gains asymétriques."""
    print("\n--- Gains asymétriques (cinéma / concert) ---")
    verifier_cas("agent 0 (préfère R), R avec R : 2", gains_asymetriques(0, 'R', 'R'), 2)
    verifier_cas("agent 0 (préfère R), B avec B : 1", gains_asymetriques(0, 'B', 'B'), 1)
    verifier_cas("agent 1 (préfère B), B avec B : 2", gains_asymetriques(1, 'B', 'B'), 2)
    verifier_cas("agent 1 (préfère B), R avec R : 1", gains_asymetriques(1, 'R', 'R'), 1)
    verifier_cas("agent 0, R avec B : -1", gains_asymetriques(0, 'R', 'B'), -1)
    verifier_cas("agent 1, B avec R : -1", gains_asymetriques(1, 'B', 'R'), -1)

    nb_preferant_rouge = 0
    for agent in range(100):
        if gains_asymetriques(agent, 'R', 'R') == 2:
            nb_preferant_rouge += 1
    verifier_cas("sur 100 agents, 50 préfèrent R", nb_preferant_rouge, 50)

    # Deux équilibres de Nash (cours 4, diapo 44) : si tous portent la même couleur,
    # aucun agent ne gagne à changer seul, même celui qui préfère l'autre couleur.
    changements_sans_perte = 0
    for agent in range(100):
        for couleur in ['R', 'B']:
            gain_si_reste = gains_asymetriques(agent, couleur, couleur)
            gain_si_change = gains_asymetriques(agent, autre(couleur), couleur)
            if gain_si_change >= gain_si_reste:
                changements_sans_perte += 1
    verifier_cas("tous R ou tous B : changer seul fait toujours perdre (deux équilibres de Nash)",
                 changements_sans_perte, 0)


def verifier_equivalence_cours():
    """Constat sur les deux règles d'Amine : avec les gains +1 / -1, la plus forte
    récompense cumulée répond toujours comme la majorité simple."""
    print("\n--- Règles du cours avec les gains +1 / -1 ---")
    # Total(R) - Total(B) = (vus R - vus B), quelle que soit la couleur portée à chaque tour.
    # On teste toutes les mémoires de 8 tours : couleur portée et couleur vue à chaque tour.
    differences = 0
    for portees in itertools.product(['R', 'B'], repeat=8):
        for vues in itertools.product(['R', 'B'], repeat=8):
            memoire = []
            for ma_couleur, vue in zip(portees, vues):
                gain = 1 if ma_couleur == vue else -1
                memoire.append(obs(ma_couleur, vue, gain))
            for couleur in ['R', 'B']:
                if majorite_simple(memoire, couleur, RNG) != plus_forte_recompense_cumulee(memoire, couleur, RNG):
                    differences += 1
    verifier_cas("même réponse sur les 65 536 mémoires de 8 tours", differences, 0)


def main():
    """Lance toutes les vérifications et s'arrête avec un code d'erreur si une échoue."""
    verifier_gagne_garde()
    verifier_majorite_recente()
    verifier_tetus()
    verifier_gains()
    verifier_equivalence_cours()
    if echecs == 0:
        print("\nToutes les vérifications sont passées.")
    else:
        print(f"\n{echecs} vérification(s) en échec.")
        sys.exit(1)


if __name__ == "__main__":
    main()
