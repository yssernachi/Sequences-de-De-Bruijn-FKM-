"""Filtres appliqués aux positions lues (angles en degrés, modulo 360)."""
import numpy as np


def ecart(a, b):
    """Plus petit écart signé entre deux angles."""
    return (a - b + 180.0) % 360.0 - 180.0


def filtre_cinematique(mesures, dt, omega_max, marge, max_rejets=20):
    """Rejette les sauts impossibles et se recale après trop de rejets."""
    sortie = np.empty_like(mesures)
    sortie[0] = mesures[0]
    rejets = 0
    for k in range(1, len(mesures)):
        # La tolérance grandit tant qu'aucune mesure n'est acceptée
        seuil = omega_max * dt * (rejets + 1) + marge
        if abs(ecart(mesures[k], sortie[k - 1])) <= seuil or rejets >= max_rejets:
            sortie[k] = mesures[k]
            rejets = 0
        else:
            sortie[k] = sortie[k - 1]
            rejets += 1
    return sortie


def filtre_median(mesures, largeur=5):
    """Médiane glissante causale, robuste au passage 360° -> 0°."""
    sortie = np.empty_like(mesures)
    for k in range(len(mesures)):
        fenetre = mesures[max(0, k - largeur + 1):k + 1]
        relatifs = ecart(fenetre, mesures[k])
        sortie[k] = (mesures[k] + np.median(relatifs)) % 360.0
    return sortie
