"""Recherche tabou pour le problème du voyageur de commerce (TSP).

Le voyageur part du dépôt situé en (0, 0), visite chaque ville une seule fois
et revient au dépôt. Le voisinage est le voisinage 2-opt (inversion d'un
segment de la tournée).

Usage :
    python tabu_search.py data/tsp20.txt
    python tabu_search.py data/tsp20.txt --iterations 300 --tabu-size 20 --seed 0
    python tabu_search.py data/tsp20.txt --benchmark
"""

import argparse
import math
import random
import time


def lire_instance(chemin):
    """Lit une instance : 1re ligne = nombre de villes, puis 'ville x y' par ligne."""
    with open(chemin) as f:
        lignes = [l for l in f.read().splitlines() if l.strip() and not l.startswith("#")]
    n = int(lignes[0])
    coordonnees = {}
    for ligne in lignes[1:n + 1]:
        ville, x, y = ligne.split()
        coordonnees[int(ville)] = (float(x), float(y))
    return coordonnees


def distance_totale(coordonnees, tournee):
    """Longueur de la tournée dépôt -> villes -> dépôt (dépôt en (0, 0))."""
    points = [(0.0, 0.0)] + [coordonnees[v] for v in tournee] + [(0.0, 0.0)]
    return sum(math.dist(points[i], points[i + 1]) for i in range(len(points) - 1))


def solution_initiale(villes, rng):
    """Tournée aléatoire."""
    tournee = list(villes)
    rng.shuffle(tournee)
    return tournee


def voisins_2opt(tournee):
    """Génère les voisins 2-opt : inversion du segment tournee[i:j]."""
    n = len(tournee)
    for i in range(n - 1):
        for j in range(i + 2, n + 1):
            yield (i, j), tournee[:i] + tournee[i:j][::-1] + tournee[j:]


def recherche_tabou(coordonnees, max_iterations=300, taille_tabou=20, seed=None):
    """Recherche tabou avec voisinage 2-opt.

    À chaque itération, on se déplace vers le meilleur voisin non tabou, même
    s'il est moins bon que la solution courante (ce qui permet de sortir des
    optimums locaux). Le mouvement inverse est rendu tabou pendant
    `taille_tabou` itérations. Critère d'aspiration : un mouvement tabou est
    accepté s'il améliore la meilleure solution connue.
    """
    rng = random.Random(seed)
    debut = time.time()

    courante = solution_initiale(coordonnees.keys(), rng)
    meilleure = courante
    meilleure_distance = distance_totale(coordonnees, courante)
    liste_tabou = []  # segments (i, j) récemment inversés

    for _ in range(max_iterations):
        meilleur_voisin, meilleur_mouvement, distance_voisin = None, None, math.inf
        for mouvement, voisin in voisins_2opt(courante):
            d = distance_totale(coordonnees, voisin)
            tabou = mouvement in liste_tabou
            if (not tabou or d < meilleure_distance) and d < distance_voisin:
                meilleur_voisin, meilleur_mouvement, distance_voisin = voisin, mouvement, d
        if meilleur_voisin is None:
            break

        courante = meilleur_voisin
        liste_tabou.append(meilleur_mouvement)
        if len(liste_tabou) > taille_tabou:
            liste_tabou.pop(0)

        if distance_voisin < meilleure_distance:
            meilleure, meilleure_distance = courante, distance_voisin

    return meilleure, meilleure_distance, time.time() - debut


def main():
    parser = argparse.ArgumentParser(description="Recherche tabou pour le TSP")
    parser.add_argument("instance", help="fichier d'instance (voir data/)")
    parser.add_argument("--iterations", type=int, default=300)
    parser.add_argument("--tabu-size", type=int, default=20)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--benchmark", action="store_true",
                        help="compare plusieurs nombres d'itérations et tailles de liste tabou")
    args = parser.parse_args()

    coordonnees = lire_instance(args.instance)

    if args.benchmark:
        print(f"{'itérations':>10} {'tabou':>6} {'distance':>10} {'temps (s)':>10}")
        for iterations in [10, 100, 300]:
            for taille in [5, 10, 20, 50]:
                _, d, t = recherche_tabou(coordonnees, iterations, taille, args.seed)
                print(f"{iterations:>10} {taille:>6} {d:>10.2f} {t:>10.2f}")
        return

    tournee, d, t = recherche_tabou(coordonnees, args.iterations, args.tabu_size, args.seed)
    print("Meilleure tournée :", tournee)
    print(f"Distance         : {d:.2f}")
    print(f"Temps de calcul  : {t:.2f} s")


if __name__ == "__main__":
    main()
