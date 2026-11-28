# Prédictions étape 3 – Amine (avant tout lancement)

## Mémoire

1. **Mémoire très courte (1 ou 2 tours)** : je pense que ça convergera lentement, parce que l'agent ne retient pas assez de partenaires pour savoir quelle couleur est majoritaire.
2. **Mémoire de 10 contre illimitée** : je pense que la mémoire illimitée convergera plus vite, parce que l'agent a plus d'observations, donc il se trompe moins sur la couleur majoritaire.
3. **Mémoire effacée tous les 20 tours** : je pense que ça ne convergera pas, parce que les agents commencent peut-être à converger pendant ces 20 tours, mais en effaçant leur mémoire ils doivent tout refaire depuis le début.
4. **Chaque agent avec une taille différente** : je pense que ça convergera moins vite, parce que les agents à petite mémoire changent souvent d'avis et ceux à grande mémoire presque jamais, donc le groupe n'avance pas ensemble.
5. **L'escalier avec une mémoire de 10** : je pense que l'escalier reste, parce que les agents décident toujours de la même façon, à la majorité.

## Voisinage (grille 10 x 10, chacun joue avec un voisin)

6. **Vitesse par rapport aux paires au hasard** : je pense que ce sera plus rapide, parce que l'agent joue avec ses voisins et la probabilité d'avoir la même couleur que son voisin est plus grande.
7. **Quartiers** : je pense que des quartiers vont se former et rester longtemps, parce qu'un agent au milieu d'un bloc ne voit que sa couleur et n'a aucune raison de changer ; seuls ceux de la frontière hésitent.
8. **Grille torique ou à bords** : je pense que la grille à bords convergera mieux, parce que les agents des coins n'ont que 2 voisins, donc ils se laissent convaincre plus facilement.
