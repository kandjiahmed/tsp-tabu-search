# Problème du voyageur de commerce : recherche tabou et modèle exact

Projet du cours *Algorithmique avancée*, Master 1 Recherche Opérationnelle (Université Paul Sabatier).

**Problème :** un voyageur part d'un dépôt situé en (0, 0), doit visiter chaque ville exactement une fois puis revenir au dépôt, en minimisant la distance totale parcourue.

Le projet compare deux approches :

| Approche | Fichier | Intérêt |
|---|---|---|
| **Recherche tabou** (métaheuristique) | `tabu_search.py` | Trouve rapidement de bonnes solutions, même sur de grandes instances. |
| **Modèle exact** (PLNE en ZIMPL, résolu avec SCIP) | `tsp_exact.zpl` | Donne la solution optimale prouvée, mais seulement sur de petites instances. |

## Recherche tabou

- **Solution initiale** : tournée aléatoire.
- **Voisinage 2-opt** : on inverse un segment de la tournée, ce qui supprime les croisements.
- **Déplacement** : vers le meilleur voisin non tabou, même s'il est moins bon, pour sortir des optimums locaux.
- **Liste tabou** : les derniers mouvements effectués sont interdits pendant un nombre fixé d'itérations.
- **Critère d'aspiration** : un mouvement tabou est accepté s'il améliore la meilleure solution connue.

Validation : sur l'instance à 8 villes, la recherche tabou retrouve la tournée optimale (340,38), vérifiée par énumération complète des tournées.

Influence des paramètres sur l'instance à 20 villes (`--benchmark`) :

| Itérations | Liste tabou | Distance | Temps |
|---|---|---|---|
| 10 | 5 à 50 | 485,59 | 0,01 s |
| 100 | 5 | 404,53 | 0,06 s |
| 100 | 20 | 399,08 | 0,07 s |
| 300 | 20 | 399,08 | 0,19 s |

Une liste tabou trop courte ne suffit pas à sortir de l'optimum local atteint ; à partir de 20 mouvements interdits, la recherche trouve une meilleure tournée.

## Modèle exact (ZIMPL)

Formulation classique du TSP symétrique :
- variable binaire `x[i,j]` = 1 si l'arête (i, j) est utilisée ;
- chaque ville a exactement 2 arêtes (une entrée, une sortie) ;
- **contraintes d'élimination des sous-tours** sur tous les sous-ensembles de villes.

Le nombre de sous-ensembles croît en 2ⁿ : ce modèle est réservé aux petites instances, ce qui illustre l'intérêt des métaheuristiques pour les grandes.

## Lancer le projet

```bash
# Recherche tabou (Python 3.8+, aucune dépendance)
python tabu_search.py data/tsp20.txt
python tabu_search.py data/tsp50.txt --iterations 300 --tabu-size 20
python tabu_search.py data/tsp20.txt --benchmark

# Modèle exact (SCIP avec support ZIMPL)
scip -f tsp_exact.zpl
```

Format des instances (`data/`) : première ligne = nombre de villes, puis une ligne `ville x y` par ville. Le fichier `tsp8_avec_depot.txt` ajoute le dépôt comme ville 0 pour le modèle exact.

## Technologies

Python · ZIMPL · SCIP

## Auteur

Ahmed Kandji
