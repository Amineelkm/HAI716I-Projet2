# Journal de bord – Ethan Baudrand

HAI716I, projet 2 partie 2, sujet B : le jeu du tee-shirt, en binôme avec Mohamed Amine EL KAMEL. Amine a codé le moteur, les deux règles du cours, l'étape 1, Mémoire et Voisinage ; moi les deux nouvelles règles, l'étape 2, Têtus et Gains asymétriques. Mes prédictions ont été écrites vendredi, avant que le moteur existe.

## En bref

- **Aucune couleur n'est favorisée :** c'est la couleur majoritaire au départ qui gagne, par effet boule de neige.
- **Avec des gains +1 / −1, la plus forte récompense cumulée est exactement la majorité simple.** Avec des gains 1 / 0, elle ne converge plus jamais.
- **Ma majorité pondérée vers le récent est la plus rapide** (17,5 tours contre 26,7).
- **Gagné-je-garde ne converge jamais** : une paire ratée échange ses couleurs. Il suffit de 5 % de têtus pour qu'elle converge à chaque fois.
- **5 % de têtus rouges font gagner le rouge 170 fois sur 200** au lieu d'environ 100.

## 1. Protocole

| Paramètre | Valeur | Pourquoi |
| --- | --- | --- |
| Agents | 100 | Assez pour ne pas dépendre de la chance, assez peu pour lancer 200 parties en quelques secondes. |
| Graines | 0 à 199 | 200 parties par mesure : si R et B ont autant de chances, on attend 100 ± 7 victoires chacune. |
| Tours au maximum | 1000 | Les parties qui convergent finissent en moins de 100 tours. |
| Mémoire | illimitée (10 pour les têtus) | La règle du cours, sans paramètre en plus. Pour les têtus, voir Impasses. |
| Gains | +1 si même couleur, −1 sinon | Ceux de Shoham et Tennenholtz. |

Une règle est une fonction de la mémoire de l'agent qui renvoie sa prochaine couleur. Tous les agents mettent à jour leur couleur en même temps. En cas d'égalité ou de mémoire vide, l'agent garde sa couleur.

## 2. Les règles

**Majorité simple** (cours 5, Shoham et Tennenholtz). Je prends la couleur que j'ai le plus vue chez mes partenaires.
_Bien :_ dès qu'une couleur prend de l'avance, on la voit plus, donc on l'adopte plus (boule de neige).
_Mal :_ près de 50 / 50, et avec une mémoire de 1, où elle revient à copier son partenaire.

**Plus forte récompense cumulée** (cours 5). Je prends la couleur qui m'a le plus rapporté quand je la portais. Le cours dit qu'elle « converge presque sûrement ».
_Bien :_ une convention installée ne bouge plus, puisqu'elle rapporte à chaque tour.
_Mal :_ au départ, car on ne sait rien d'une couleur qu'on n'a jamais portée.

**Gagné-je-garde / perdu-je-change** (la mienne). Si mon dernier tour a rapporté, je garde ma couleur, sinon je change. C'est PAVLOV de la partie 1, appliqué aux tee-shirts.
_Mal, par construction :_ une paire qui perd est forcément un R et un B. Les deux changent et échangent leurs couleurs, donc le nombre de rouges ne bouge jamais. Au dilemme, changer ensemble réconciliait deux PAVLOV ; ici, ça les fait se rater à nouveau.
_Bien :_ face à des agents qui ne changent pas, comme les têtus, car celui qui perd contre eux change seul.

**Majorité pondérée vers le récent** (la mienne, tirée de la majorité simple). Une observation compte d'autant plus qu'elle est récente : poids 1 pour la plus ancienne, 2 pour la suivante, etc.
_Bien :_ elle suit la population avec moins de retard, et une mémoire de 10 ne donne jamais d'égalité (poids total 55, impair).
_Mal :_ avec une mémoire de 1 ou 2, la dernière observation décide seule et la règle copie son partenaire.

## 3. Étape 1 : quelle couleur l'emporte ?

`python3 etape1.py --graines 200` : les deux règles du cours, sur 200 parties.

| Mesure | Résultat |
| --- | --- |
| Parties convergées | 200 / 200 |
| Tours (moyenne / max) | 26,7 / 79 |
| Victoires R / B | 107 / 93 |
| La couleur majoritaire au départ gagne | 168 / 183 |

**Aucune couleur n'est favorisée.** 107 contre 93, c'est dans l'écart du hasard (100 ± 7). Ce qui décide, c'est le départ. Une couleur un peu majoritaire au premier tour est plus vue, donc plus adoptée, et elle gagne 168 fois sur 183. Les 17 autres parties partaient à 50 / 50.

## 4. Étape 2 : comparaison des quatre règles

**Prédictions :**
1. Avec gagné-je-garde, certaines parties ne convergeront pas.
2. Les deux majorités convergent toujours, la pondérée un peu plus vite.
3. La plus forte récompense cumulée est la plus sûre et la plus lente : chaque agent n'apprend que par ses propres gains. C'est aussi la plus représentative de la vie réelle, où l'on juge sur ce qu'on a vécu.

`python3 etape2.py` :

| Règle | Convergées | Tours (moyenne / max) |
| --- | --- | --- |
| Majorité simple | 200 / 200 | 26,7 / 79 |
| Plus forte récompense cumulée | 200 / 200 | 26,7 / 79 |
| Gagné-je-garde | **0 / 200** | – |
| Majorité pondérée vers le récent | 200 / 200 | **17,5 / 36** |

![Étape 2](captures/ethan_etape2.png)

![Part de rouge](../figures/etape2_part_rouge_m0_pm1.png)

**Écarts :**
- **Prédiction 1 : en dessous de la réalité.** Aucune partie ne converge, pas seulement certaines. Une paire qui perd est forcément un R et un B : les deux changent et échangent leurs couleurs, donc le nombre de rouges ne bouge jamais et la part de rouge reste plate.
- **Prédiction 2 : juste**, et la pondérée gagne plus que prévu : 9 tours en moyenne, et un pire cas deux fois plus court. Avec une mémoire illimitée, la majorité simple traîne les observations du début, prises quand la population était à 50 / 50.
- **Prédiction 3 : fausse.** La plus forte récompense cumulée donne les mêmes parties que la majorité simple, graine par graine. Avec des gains ±1, voir du rouge fait toujours monter « total rouge − total bleu » de 1, quelle que soit la couleur portée. Comparer les totaux revient donc à compter les couleurs vues : c'est la majorité simple. `verifier_regles.py` le vérifie sur les 65 536 mémoires de 8 tours.
- J'avais raisonné avec des gains 1 / 0. Avec ces gains, elle ne converge jamais (`etape2.py --gains 01 --memoire 10`). Une couleur jamais portée vaut 0, et la sienne vaut 0 ou plus, donc personne ne change. Le « converge presque sûrement » du cours suppose qu'un échec coûte. Côté vie réelle, juger sur son vécu revient ici à compter ce qu'on a vu : la règle « réaliste » ne fait pas mieux que la majorité.

**Conclusion :** la plus rapide est la majorité pondérée, et les trois majorités sont aussi sûres les unes que les autres (200 / 200). Une bonne règle suit la population : gagné-je-garde ne regarde que sa propre paire.

## 5. Étape 3 : les quatre modifications

### Têtus (moi)

5 % des agents ne changent jamais. Il y a deux expériences : des têtus avec leur couleur de départ, et des têtus tous rouges (`regle_tetu_rouge`). Le moteur tirant lui-même les couleurs de départ, un têtu rouge tiré en bleu passe en rouge au premier tour.

**Prédictions :**
1. Presque aucune convergence stricte, puisque des têtus des deux couleurs ne seront jamais d'accord.
2. Avec les majorités, les autres se mettent quand même d'accord.

`python3 tetus.py` :

| Règle | Têtus au hasard : tous pareils / ≥ 95 % d'accord | Têtus rouges : finit rouge |
| --- | --- | --- |
| Majorité simple et récompense cumulée | 14 / 200 | 170 / 200 |
| Majorité pondérée | 14 / 200 | 186 / 200 |
| Gagné-je-garde | 14 / 14 | **200 / 200** |

![Têtus](captures/ethan_tetus.png)

![Têtus au hasard](../figures/tetus_au_5pct.png)

**Les deux prédictions sont justes.**
- Les 14 convergences sont exactement les parties où les 5 têtus avaient la même couleur (12,5 attendues sur 200).
- Des têtus rouges font gagner le rouge 170 fois au lieu d'environ 100. Ils ne gagnent pas toujours, car une majorité bleue déjà installée ne se renverse pas.

### Gains asymétriques (moi)

C'est le jeu cinéma / concert du cours 4. Les agents pairs préfèrent R, les impairs B. Être ensemble rapporte 2 dans sa couleur préférée et 1 dans l'autre ; se rater coûte −1. Ce sont les valeurs du cours (3 / 2 / 0) moins 1, pour garder l'échec à −1 du jeu de base : c'est le même jeu.

**Prédictions :**
1. Les deux majorités et gagné-je-garde ne changent pas, car elles ne regardent pas la valeur des gains.
2. La récompense cumulée ralentit, car chaque agent tire vers sa couleur préférée.
3. R et B gagnent autant l'un que l'autre, et la convention tient : ce sont deux équilibres de Nash.

`python3 gains_asymetriques.py` :

| Règle | Gains de base | Gains asymétriques | Parties identiques |
| --- | --- | --- | --- |
| Les deux majorités, gagné-je-garde | – | – | 200 / 200 |
| Plus forte récompense cumulée | 200 conv., 26,7 tours | **197 conv., 74,7 tours** | 0 / 200 |

![Gains asymétriques](captures/ethan_gains.png)

**Les trois prédictions sont justes.** La récompense cumulée met presque trois fois plus de tours, et c'est le seul cas où elle se sépare de la majorité simple. R gagne 100 fois et B 97. Une fois tous d'accord, personne ne change, même ceux qui préfèrent l'autre couleur : changer seul ferait passer de 1 à −1.

### Mémoire

On teste plusieurs tailles de mémoire, de 1 à illimitée, puis une mémoire effacée tous les k tours. Seule la mémoire est effacée, l'agent garde sa couleur.

**Prédictions :**
1. Avec une mémoire de 1, les majorités ne convergent plus : elles copient leur partenaire, et une paire R / B échange ses couleurs.
2. Gagné-je-garde n'est pas touchée : elle ne regarde que le dernier tour.

`python3 memoire.py taille` puis `python3 memoire.py remise` (majorité simple) :

| Mémoire | 1 | 2 | 5 | 10 | illimitée | illimitée, effacée tous les 5 tours |
| --- | --- | --- | --- | --- | --- | --- |
| Tours moyens | **bloquée (0 / 200)** | 19,3 | 18,8 | 23,0 | 26,7 | 23,5 |

![Mémoire : taille](captures/ethan_memoire.png)

![Mémoire effacée](captures/ethan_remise.png)

- **Prédiction 1 : juste.** Avec une mémoire de 1, les deux majorités restent à 0 / 200.
- **Prédiction 2 : juste.** Gagné-je-garde reste à 0 / 200 quelle que soit la taille de la mémoire.
- **Non prévu :**
  - Dès une mémoire de 2, la majorité simple converge : deux observations différentes donnent une égalité, l'agent garde sa couleur, et ça casse l'échange. La pondérée, elle, bloque encore en mémoire 2, puisque sa dernière observation l'emporte toujours.
  - Plus la mémoire est longue, plus c'est lent (18,8 tours en mémoire 5, 26,7 en illimitée) : une longue mémoire garde les rencontres du début, faites à 50 / 50.
  - Effacer la mémoire accélère la majorité, pour la même raison. L'agent garde sa couleur, donc effacer revient à oublier le début de la partie.

### Voisinage

Les 100 agents sont sur une grille 10 × 10. Chacun joue avec un de ses 4 voisins encore libres, tiré au hasard ; celui qui n'a plus de voisin libre ne joue pas ce tour. On compare une grille torique (les bords se rejoignent) et une grille à bords, sur 20 graines, car une partie prend environ 2 s.

**Prédiction :** des zones de chaque couleur se forment, avec des frontières qui restent bloquées : au bord d'une zone, la majorité de mes voisins a ma couleur.

`python3 voisinage.py comparaison`, puis la même commande avec `--memoire 3` (majorité simple) :

| Appariement | Mémoire illimitée | Mémoire 3 |
| --- | --- | --- |
| Paires au hasard | 20 / 20 | 20 / 20, 21 tours |
| Grille torique | **1 / 20** | 20 / 20, 81 tours |
| Grille à bords | **0 / 20** | 19 / 20 |

![Voisinage](captures/ethan_voisinage.png)

![Grille après 1000 tours](captures/ethan_grille.png)

**Prédiction juste.** Sur la grille finale (`python3 voisinage.py grille --graine 0`, # = rouge), une bande bleue et une bande rouge se figent : au milieu d'une zone, on ne voit que sa couleur, et à la frontière la longue mémoire fait garder la sienne.

**Non prévu :** l'ampleur du blocage. Avec une mémoire illimitée, presque rien ne converge en 1000 tours. Avec une mémoire de 3, les agents de la frontière oublient vite, la frontière bouge jusqu'à ce qu'une zone disparaisse, mais la convergence reste 4 fois plus lente qu'au hasard.

## 6. Refaire

Depuis `partie2/`, avec matplotlib. Les graines sont fixées, donc les chiffres sont identiques d'une fois sur l'autre.

| Résultat | Commande |
| --- | --- |
| Tests des règles sur de fausses mémoires | `python3 verifier_regles.py` |
| Étape 2 | `python3 etape2.py` |
| Étape 2 avec des gains 1 / 0 | `python3 etape2.py --gains 01 --memoire 10` |
| Têtus, 5 % | `python3 tetus.py` |
| Gains asymétriques | `python3 gains_asymetriques.py` |
| Mémoire : taille, puis mémoire effacée | `python3 memoire.py taille`, `python3 memoire.py remise` |
| Voisinage (20 graines, 2 min), puis la grille finale | `python3 voisinage.py comparaison` (`--memoire 3`), `python3 voisinage.py grille --graine 0` |

![Tests](captures/ethan_verifier.png)

## 7. Impasses

- **Têtus trop lents avec une mémoire illimitée.** Les parties vont jusqu'à 1000 tours, et chaque agent relit toute sa mémoire à chaque tour. Au bout de 10 minutes, la série n'était pas finie. Je suis passé à une mémoire de 10, ce qui donne les mêmes conclusions à l'étape 2.
- **On ne peut pas choisir les couleurs de départ.** D'où le têtu rouge, qui ne devient rouge qu'au premier tour.
