"""Autres constructions des séquences de De Bruijn, pour comparer avec FKM."""


def fkm_flux(k, n):
    """FKM itératif : produit les symboles un par un, en mémoire O(n)."""
    a = [0]
    while a:
        p = len(a)
        if n % p == 0:
            yield from a
        # Mot suivant : on répète le mot jusqu'à la longueur n, puis on incrémente
        a = [a[i % p] for i in range(n)]
        while a and a[-1] == k - 1:
            a.pop()
        if a:
            a[-1] += 1


def hierholzer(k, n):
    """Cycle eulérien du graphe de De Bruijn, en mémoire O(k**n)."""
    nb_sommets = k ** (n - 1)
    prochaine = [0] * nb_sommets
    pile, lettres, cycle = [0], [], []
    while pile:
        v = pile[-1]
        if prochaine[v] < k:
            x = prochaine[v]
            prochaine[v] += 1
            pile.append((v * k + x) % nb_sommets)
            lettres.append(x)
        else:
            pile.pop()
            if lettres:
                cycle.append(lettres.pop())
    return cycle[::-1]


def est_de_bruijn(sequence, k, n):
    """Vérifie que chaque mot de longueur n apparaît exactement une fois."""
    if len(sequence) != k**n:
        return False
    s = list(sequence) + list(sequence[:n - 1])
    return len({tuple(s[i:i + n]) for i in range(k**n)}) == k**n
