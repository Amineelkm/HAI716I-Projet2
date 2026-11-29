# Journal de bord – Mohamed Amine EL KAMEL

HAI716I – Projet 2 (partie 2), sujet B : le jeu du tee-shirt, en binôme avec Ethan Baudrand. J'ai codé le moteur, les deux règles du cours, l'étape 1 et les modifications **Mémoire** et **Voisinage**. Ethan a codé les deux nouvelles règles, les mesures et graphiques de l'étape 2, et les modifications **Têtus** et **Gains asymétriques**. J'ai relancé ses scripts moi-même pour ce journal.

**Méthode.** Chaque résultat suit le cycle **données → hypothèse → expérience → nouvelles données** : une observation donne une hypothèse, une expérience la teste, et son résultat ouvre la question suivante. La section 9 résume ces cycles, et la section 11 donne la commande de chaque résultat.

## 1. Organisation

**Pourquoi le sujet B :** il porte sur l'émergence d'une convention sans chef (les normes émergentes du cours 5), et il prolonge la partie 1 : c'est encore un jeu répété, où une règle choisit une action à partir de l'historique. Les parties sont courtes, donc on peut en lancer 200 par mesure et parler de tendances plutôt que d'un seul cas.

**Répartition :** moi le moteur, l'étape 1, la Mémoire et le Voisinage ; Ethan les nouvelles règles, l'étape 2, les Têtus et les Gains asymétriques. Avant de coder, on a fixé ensemble la forme d'une règle et du moteur (`CONTRAT.md`), pour que chacun avance sans attendre l'autre.

## 2. Protocole

| Paramètre               | Choix                            | Pourquoi                                                                     |
| ----------------------- | -------------------------------- | ---------------------------------------------------------------------------- |
| Population              | 100 agents                       | 200 parties en quelques secondes ; 100 = grille 10 × 10 pour le Voisinage    |
| Gains                   | +1 si même couleur, **−1** sinon | avec 0 au lieu de −1, HCR ne converge jamais (cycle 1)                       |
| Mise à jour             | simultanée, après le tour        | personne ne voit la nouvelle couleur des autres avant de décider             |
| Égalité ou mémoire vide | l'agent **garde** sa couleur     | rien ne le pousse à changer ; ce choix compte beaucoup (escalier, mémoire 2) |
| Mémoire                 | illimitée par défaut             | cas de référence ; la taille est testée à l'étape 3                          |
| Tours maximum           | 1000                             | les parties qui convergent finissent en moins de 100 tours                   |
| Graines                 | 0 à 199 (20 pour le Voisinage)   | le Voisinage est lent (environ 2 s par partie)                               |

**On mesure :** les parties convergées (tous de la même couleur), le nombre de tours, la couleur gagnante, et si elle était majoritaire au départ. Une seule graine par partie : les mêmes commandes redonnent exactement les mêmes chiffres (vérifié sur deux machines).

**Le moteur a évolué une fois.** Pour l'étape 3, j'ai seulement ajouté des options (taille de mémoire par agent, effacement de la mémoire, couleurs finales), pour ne pas casser l'étape 1 ni le code d'Ethan. Le Voisinage est dans `voisinage.py` et se branche sur le moteur grâce au contrat.

## 3. Étape 1 : le jeu de base

**Les deux règles du cours** (cours 5, d'après Shoham et Tennenholtz) :

- **Majorité simple :** je prends la couleur que j'ai le plus vue chez mes partenaires ; en cas d'égalité, je garde la mienne. _Devrait bien marcher_ dès qu'une couleur est un peu majoritaire : on la voit plus, on l'adopte, elle grandit. _Devrait mal marcher_ quand la population est à 50/50 : rien ne domine dans les mémoires, c'est le hasard qui décide.
- **Plus forte récompense cumulée (HCR) :** je prends la couleur qui m'a le plus rapporté. D'après le cours, elle converge presque sûrement. _Devrait bien marcher_ car elle se base sur ce que l'agent a vraiment gagné. _Devrait mal marcher_ pour un agent qui n'a jamais porté une couleur : il ne sait rien d'elle.

![Étape 1](captures/amine_etape1.png)

![Étape 1, mémoire 10](captures/amine_etape1_memoire10.png)

| 200 parties                            | Mémoire illimitée | Mémoire 10 |
| -------------------------------------- | ----------------- | ---------- |
| Convergées                             | 200 / 200         | 200 / 200  |
| Tours : moyenne / max                  | 26,7 / 79         | 23,0 / 54  |
| Rouge / bleu                           | 107 / 93          | 108 / 92   |
| La couleur majoritaire au départ gagne | 168 / 183         | 169 / 183  |

![Part de rouge au départ et couleur gagnante](../figures/amine_etape1_depart.png)

Chaque point est une partie : à gauche de 50 % le bleu gagne presque toujours, à droite le rouge, et les parties les plus longues partent près de 50 %.

**Quelle couleur l'emporte ? Aucune.** Le rouge gagne 107 fois sur 200 : avec une chance sur deux, on attend 100 ± 7, donc c'est du hasard. Ce qui décide, c'est la **majorité du départ** : elle gagne 168 fois sur 183 (les 17 autres parties partaient à 50/50). Plus une couleur est fréquente, plus on la voit, plus on l'adopte. Quand le départ est serré, la partie dure plus longtemps.

**Cycle 1 – gains 0/1.** J'ai d'abord mis 0 en cas d'échec. HCR ne convergeait jamais (0 partie sur 5). Hypothèse : un agent rouge n'a jamais porté le bleu, donc le bleu lui a rapporté 0, et le rouge toujours au moins 0 : il ne change jamais. Avec −1 en cas d'échec, 200 parties sur 200 convergent.

**Cycle 2 – HCR = majorité.** Les deux règles donnent exactement les mêmes chiffres, partie par partie. Bug ? Non, c'est démontrable : si mon partenaire est rouge, soit je portais rouge (+1 pour le rouge), soit bleu (−1 pour le bleu). Dans les deux cas, l'écart « récompense rouge − récompense bleu » monte de 1, comme « rouges vus − bleus vus ». Les deux règles décident donc pareil. Prédiction : elles se sépareront si les gains deviennent asymétriques (section 8).

**Cycle 3 – l'escalier.**

![Trace d'une partie](captures/amine_trace_hcr.png)

En suivant une partie tour par tour, la part de rouge ne bouge qu'aux tours **impairs**. Hypothèse : aux tours pairs, l'agent a vu un nombre pair de partenaires, donc il peut y avoir égalité, et il garde sa couleur. Sur 200 parties : 2399 changements aux tours impairs, **0** aux tours pairs. Question suivante : et avec une mémoire limitée ? (section 5).

## 4. Étape 2 : les règles d'Ethan

Ethan a ajouté deux règles absentes du cours (détails dans son journal) :

- **Gagné-garde / perdu-change :** si j'ai gagné au dernier tour, je garde ma couleur, sinon je change. C'est PAVLOV de la partie 1. _Devrait bien marcher_ car un agent qui gagne ne bouge plus. _Devrait mal marcher_ car dans une paire rouge-bleu, les deux perdent et changent en même temps.
- **Majorité pondérée vers le récent :** comme la majorité, mais la dernière observation compte le plus (poids 1, 2, 3…). _Devrait bien marcher_ car elle suit la majorité du moment. _Devrait mal marcher_ avec très peu de mémoire, car la dernière observation décide seule.

| 200 parties, mémoire illimitée | Convergées  | Tours moyens |
| ------------------------------ | ----------- | ------------ |
| Majorité simple, HCR           | 200 / 200   | 26,7         |
| Majorité récente               | 200 / 200   | **17,5**     |
| Gagné-garde                    | **0 / 200** | –            |

![Étape 2 : tours avant convergence](../figures/etape2_histogrammes_m0_pm1.png)

La majorité récente est la plus rapide, car elle suit la majorité du moment. Gagné-garde ne converge jamais : dans une paire rouge-bleu, les deux perdent et changent, donc ils **échangent** leurs couleurs, et le nombre de rouges ne bouge jamais.

## 5. Étape 3 – Mémoire (ma modification)

**Ce que je teste :** des tailles de mémoire de 1 à illimitée, une mémoire effacée tous les k tours (on efface la mémoire, pas la couleur), et des tailles différentes selon les agents (tirées entre 1 et 20).

**Mes prédictions (samedi 28/11, 13h46, avant tout lancement ; fichier `journal/predictions_etape3.md` poussé avant les résultats) :**

1. Mémoire très courte (1 ou 2) : convergence lente, car l'agent ne retient pas assez de partenaires.
2. Mémoire illimitée plus rapide que 10, car l'agent a plus d'observations.
3. Mémoire effacée tous les 20 tours : pas de convergence, car tout est à refaire.
4. Tailles différentes : plus lent, car le groupe n'avance pas ensemble.
5. L'escalier reste avec une mémoire de 10.

![Mémoire : taille](captures/amine_e3_memoire.png)

![Mémoire : taille, graphique](../figures/amine_memoire_taille.png)

**Prédiction 1 : en partie fausse.** La mémoire 1 est **bloquée** (0 sur 200) : l'agent copie son dernier partenaire, donc une paire rouge-bleu échange ses couleurs, comme gagné-garde. La mémoire 2, au contraire, est parmi les plus rapides (19,3 tours) : avec deux observations différentes, il y a égalité, l'agent garde sa couleur, et ça suffit à casser l'échange. La majorité récente bloque aussi en mémoire 2, car la dernière observation l'emporte toujours : c'est une mémoire de 1 déguisée.

**Prédiction 2 : fausse.** Plus la mémoire est longue, plus c'est lent (18,8 tours en mémoire 5, 23,0 en mémoire 10, 26,7 en illimitée). Une longue mémoire garde les rencontres du début, quand tout était à 50/50, et ça freine. Le meilleur choix est une mémoire courte, mais pas de 1.

| Expérience                | Majorité (tours moyens) | Majorité récente |
| ------------------------- | ----------------------- | ---------------- |
| Jamais effacée            | 26,7                    | 17,5             |
| Effacée tous les 20 tours | 25,2                    | 17,5             |
| Effacée tous les 5 tours  | 23,5                    | 22,3             |
| Mémoire 10 pour tous      | 23,0                    | 16,7             |
| Tailles mixtes de 1 à 20  | 22,3                    | 17,6             |

![Mémoire effacée](captures/amine_e3_remise.png)

![Tailles mixtes](captures/amine_e3_mixte.png)

**Prédiction 3 : fausse.** Tout converge, et effacer accélère même la majorité. Je pensais que l'agent repartait de zéro, mais on efface la mémoire, pas la couleur : avec une mémoire vide, il garde sa couleur. Effacer revient à oublier le début de la partie, comme une mémoire courte. La majorité récente, elle, ralentit : elle suivait déjà le récent, et effacer lui fait seulement perdre de l'information.

**Prédiction 4 : pas confirmée.** Moins d'un tour d'écart, dans un sens différent selon la règle : c'est du hasard. Les quelques agents à mémoire 1 sont entraînés par les autres. Le blocage de la mémoire 1 est donc **collectif** : il faut que tout le monde copie.

**Prédiction 5 : fausse (fin du cycle 3).**

![Escalier](captures/amine_e3_escalier.png)

![Escalier, graphique](../figures/amine_escalier.png)

L'escalier n'existe qu'en mémoire illimitée. Avec une mémoire pleine, une observation entre et une sort à chaque tour, donc l'avis peut changer à n'importe quel tour. La majorité récente n'a jamais d'escalier, même en illimitée, car ses poids rendent les égalités presque impossibles : ça confirme que l'escalier venait des égalités.

## 6. Étape 3 – Voisinage (ma modification)

**Ce que je teste :** les 100 agents sont sur une grille 10 × 10 et jouent avec un de leurs 4 voisins (haut, bas, gauche, droite), tiré au hasard parmi ceux encore libres ; un agent sans voisin libre ne joue pas ce tour. Je compare deux grilles : **torique** (les bords se rejoignent, tout le monde a 4 voisins) et **à bords** (2 ou 3 voisins sur les bords).

**Mes prédictions (même heure) :**

6. La grille converge plus vite que les paires au hasard, car on a plus de chances d'avoir la même couleur que son voisin.
7. Des quartiers vont se former et rester longtemps.
8. La grille à bords converge mieux, car les coins n'ont que 2 voisins et se laissent convaincre plus facilement.

![Voisinage](captures/amine_e3_voisinage.png)

**Prédiction 6 : fausse.** Avec une mémoire illimitée, presque rien ne converge en 1000 tours (1 partie sur 20 en grille torique, 0 sur 20 à bords, contre 20 sur 20 au hasard). Ressembler à ses voisins est justement ce qui bloque : chacun est conforté par son entourage, et la couleur majoritaire ne traverse plus la grille.

**Prédiction 8 : fausse.** La grille à bords fait encore moins bien. Moins de voisins, c'est moins d'échanges : un coin garde sa couleur.

**Prédiction 7 : confirmée.**

![Grille après 1000 tours](../figures/amine_grille.png)

Après 1000 tours, une bande bleue au centre et du rouge sur les côtés. La grille est torique, donc la gauche et la droite se touchent : c'est **un seul** quartier rouge. Au milieu d'un quartier, on ne voit que sa couleur ; à la frontière, on voit les deux, et la longue mémoire fait garder sa couleur. La frontière est figée.

**Hypothèse suivante :** c'est l'inertie de la mémoire longue qui fige les frontières (on l'a vue en section 5). Je n'avais pas écrit de prédiction personnelle avant de lancer cette expérience ; l'hypothèse vient des résultats précédents.

![Voisinage, mémoire 3](captures/amine_e3_voisinage_m3.png)

![Voisinage : mémoire illimitée contre mémoire 3](../figures/amine_voisinage.png)

**Confirmée :** avec une mémoire de 3, la grille torique passe de 1 à 20 parties convergées sur 20, et la grille à bords de 0 à 19. Les agents de la frontière oublient vite et changent d'avis, donc la frontière bouge jusqu'à ce qu'un quartier disparaisse. Mais ça reste environ 4 fois plus lent qu'avec des paires au hasard (81 tours contre 21).

## 7. Étape 3 – Têtus (modification d'Ethan)

5 % des agents ne changent jamais de couleur, avec une mémoire de 10. Ethan teste des têtus de couleur tirée au hasard, puis des têtus tous rouges. Ses prédictions sont dans son journal ; je reprends ses résultats, relancés chez moi.

![Têtus](captures/amine_e3_tetus.png)

![Têtus rouges](../figures/tetus_rouges_5pct.png)

- **Têtus au hasard :** 14 parties sur 200 seulement finissent toutes de la même couleur, mais toutes arrivent à 95 % d'accord (sauf avec gagné-garde). Il faut que les 5 têtus aient la même couleur, ce qui arrive 2 fois sur 32 (12,5 parties attendues sur 200) : c'est cohérent. Sinon, les têtus restent comme de petits îlots.
- **Têtus rouges :** le rouge gagne 170 fois sur 200 avec la majorité, contre 107 sans têtus. 5 % suffisent à orienter la convention.
- **Gagné-garde converge enfin, 200 fois sur 200, vers le rouge.** Un agent bleu qui rencontre un têtu rouge perd et passe au rouge, et le têtu ne bouge pas : le nombre de rouges ne peut que monter. Les têtus cassent l'échange qui bloquait cette règle.

## 8. Étape 3 – Gains asymétriques (modification d'Ethan) et fin du cycle 2

Comme le jeu cinéma / concert du cours 4 : se retrouver rapporte 2 à celui qui préfère cette couleur et 1 à l'autre, se rater coûte −1. Les agents pairs préfèrent le rouge, les impairs le bleu.

![Gains asymétriques](captures/amine_e3_gains_asym.png)

![Gains asymétriques, part de rouge](../figures/gains_asymetriques_part_rouge.png)

**Ma prédiction du cycle 2 est confirmée.** La majorité, la majorité récente et gagné-garde donnent exactement les mêmes 200 parties qu'avec les gains de base : elles ne regardent pas les gains. HCR, au contraire, ne refait **aucune** des 200 parties à l'identique. C'est la seule règle qui regarde les gains, et elle se sépare enfin de la majorité.

Pour HCR, c'est aussi beaucoup plus long : 74,7 tours en moyenne contre 26,7, et 3 parties qui ne convergent pas. Chaque agent est tiré vers **sa** couleur préférée, et comme la moitié préfère le rouge et l'autre le bleu, la population se dispute plus longtemps. Aucune couleur n'est favorisée (100 rouges, 97 bleus).

## 9. Récapitulatif des cycles

| Cycle | Données                                        | Hypothèse                                     | Expérience                             | Résultat → question suivante                         |
| ----- | ---------------------------------------------- | --------------------------------------------- | -------------------------------------- | ---------------------------------------------------- |
| 1     | HCR bloquée avec des gains 0/1                 | une couleur jamais portée rapporte toujours 0 | gains ±1                               | 200/200 → les deux règles donnent les mêmes chiffres |
| 2     | HCR = majorité                                 | bug ou équivalence ?                          | démonstration, puis gains asymétriques | équivalentes seulement avec des gains symétriques    |
| 3     | la part de rouge ne bouge qu'aux tours impairs | les égalités bloquent aux tours pairs         | comptage sur 200 parties               | 2399 / 0 → et avec une mémoire limitée ?             |
| 4     | la mémoire 10 est plus rapide                  | les vieilles observations freinent            | tailles de 1 à illimitée               | plus court = plus rapide, sauf 1 (bloqué)            |
| 5     | la mémoire courte accélère                     | effacer = oublier le début                    | mémoire effacée                        | plus rapide → et des tailles mélangées ?             |
| 6     | la mémoire 1 bloque                            | blocage individuel ou collectif ?             | tailles mixtes                         | aucun effet : collectif                              |
| 7     | l'escalier vient des égalités                  | il disparaît avec une mémoire pleine          | comptage en mémoire limitée            | disparaît : confirmé                                 |
| 8     | sur la grille, rien ne converge                | des quartiers se figent                       | dessin de la grille                    | quartiers figés → à cause de la mémoire ?            |
| 9     | la mémoire longue crée de l'inertie            | une mémoire courte débloque                   | grille, mémoire 3                      | 20/20 : confirmé                                     |

## 10. Impasses

- **Gains 0/1 :** HCR bloquée (cycle 1). L'option `--gains 01` permet de refaire l'impasse.
- **Prédictions :** ma première version contenait des erreurs de compréhension (j'avais inversé les deux grilles). Je les ai corrigées avant de lancer quoi que ce soit.
- **Voisinage en mémoire 3 :** lancé sans prédiction écrite ; c'est le test d'une hypothèse tirée des résultats.
- **matplotlib manquant :** le script d'Ethan plantait chez moi. Ce n'était pas un bug : il fallait installer la bibliothèque (indiqué dans le README).
- **Renommage :** les expériences ont été lancées avec un seul script, `etape3_amine.py` (nom visible sur les captures), puis découpé en `memoire.py` et `voisinage.py` comme les fichiers d'Ethan. J'ai relancé plusieurs expériences : chiffres identiques.
- **Git :** un `pull` refusé à cause d'une modification par erreur du journal d'Ethan (annulée avec `git restore`), et un dossier bloqué par VS Code sous Windows (supprimé à la main).

## 11. Refaire chaque résultat

Depuis `partie2/`. Graines 0 à 199 (0 à 19 pour le Voisinage), 100 agents, 1000 tours maximum, gains ±1, sauf indication. Les graphiques demandent `python -m pip install matplotlib`.

| Résultat                   | Commande                                                              | Paramètres                            |
| -------------------------- | --------------------------------------------------------------------- | ------------------------------------- |
| Étape 1                    | `python etape1.py --graines 200`                                      | mémoire illimitée                     |
| Étape 1, mémoire 10        | `python etape1.py --graines 200 --memoire 10`                         | mémoire 10                            |
| Trace (escalier)           | `python etape1.py --regle hcr --trace 3`                              | graine 3                              |
| Impasse des gains 0/1      | `python etape1.py --regle hcr --gains 01 --graines 5 --max-tours 200` | graines 0 à 4                         |
| Étape 2 (Ethan)            | `python etape2.py`                                                    | 4 règles                              |
| Mémoire : taille           | `python memoire.py taille`                                            | mémoire 1, 2, 3, 5, 10, 50, illimitée |
| Mémoire : effacée          | `python memoire.py remise`                                            | tous les 5, 10, 20, 50 tours          |
| Mémoire : tailles mixtes   | `python memoire.py mixte`                                             | tailles tirées entre 1 et 20          |
| Escalier                   | `python memoire.py escalier`                                          | mémoire 1, 2, 3, 10, illimitée        |
| Voisinage                  | `python voisinage.py comparaison`                                     | grille 10 × 10, 20 graines            |
| Voisinage, mémoire 3       | `python voisinage.py comparaison --memoire 3`                         | mémoire 3                             |
| Grille dessinée            | `python voisinage.py grille --graine 0`                               | graine 0                              |
| Têtus (Ethan)              | `python tetus.py`                                                     | 5 % de têtus, mémoire 10              |
| Gains asymétriques (Ethan) | `python gains_asymetriques.py`                                        | gains 2 / 1 / −1                      |
| Mes graphiques             | `python figures_amine.py`                                             | après les commandes ci-dessus         |

## 12. Conclusion

- Aucune couleur n'est favorisée : c'est la majorité du départ, amplifiée par le hasard des rencontres, qui gagne.
- Avec des gains symétriques, HCR et la majorité sont la même règle ; elles ne se séparent qu'avec des gains asymétriques.
- Une mémoire courte converge plus vite, mais une mémoire de 1 bloque tout. Il faut un peu d'inertie, mais pas trop.
- Sur une grille, des quartiers se figent quand la mémoire est longue ; une mémoire courte les débloque, mais reste 4 fois plus lente.
- Quelques têtus suffisent à imposer leur couleur, et même à débloquer gagné-garde.
- Sur 8 prédictions, une seule était entièrement juste (les quartiers). Chaque erreur a une explication, et c'est elle qui a lancé le cycle suivant.
