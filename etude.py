"""Étude paramétrique : python src/etude.py [--essais 20]"""
import argparse
import csv

import numpy as np

from codeur import Codeur
from filtres import ecart, filtre_cinematique, filtre_median


def position_moteur(t, omega=250.0, tau=0.15):
    """Réponse indicielle d'un moteur CC du premier ordre (degrés)."""
    return omega * (t + tau * (np.exp(-t / tau) - 1.0))


def mesurer(codeur, angles, p_bit, rng):
    """Lit la piste en inversant chaque bit avec la probabilité p_bit."""
    mesures = np.empty_like(angles)
    for k, angle in enumerate(angles):
        mot = codeur.lire(int(angle / codeur.pas) % codeur.N)
        mot = [b ^ int(rng.random() < p_bit) for b in mot]
        mesures[k] = codeur.decoder(mot) * codeur.pas
    return mesures


def erreur_moyenne(estime, vrai):
    return float(np.mean(np.abs(ecart(estime, vrai))))


def essai(codeur, p_bit, graine, dt=1e-3, duree=1.5):
    rng = np.random.default_rng(graine)
    vrai = position_moteur(np.arange(0.0, duree, dt)) % 360.0
    brut = mesurer(codeur, vrai, p_bit, rng)
    cine = filtre_cinematique(brut, dt, 300.0, 1.5 * codeur.pas)
    return (erreur_moyenne(brut, vrai),
            erreur_moyenne(filtre_median(brut), vrai),
            erreur_moyenne(cine, vrai))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--essais", type=int, default=10)
    args = parser.parse_args()

    entetes = ["n", "p_bit", "brut", "median", "cinematique"]
    lignes = []
    for n in range(5, 11):
        codeur = Codeur(n)
        for p_bit in (0.001, 0.005, 0.01):
            resultats = [essai(codeur, p_bit, g) for g in range(args.essais)]
            moyennes = np.mean(resultats, axis=0)
            lignes.append([n, p_bit] + [round(float(x), 3) for x in moyennes])

    with open("resultats.csv", "w", newline="") as f:
        csv.writer(f).writerows([entetes] + lignes)
    for ligne in [entetes] + lignes:
        print(*ligne, sep="\t")


if __name__ == "__main__":
    main()
