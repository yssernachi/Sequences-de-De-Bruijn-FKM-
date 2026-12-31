import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from fkm import fkm_de_bruijn
from simulation import simulate_system


def trajectoire():
    t, vrai, mesure, filtre = simulate_system(p_bit=0.01)
    plt.figure(figsize=(9, 4))
    plt.plot(t, np.rad2deg(mesure), color="0.7", label="Mesure brute")
    plt.plot(t, np.rad2deg(vrai), label="Position vraie")
    plt.plot(t, np.rad2deg(filtre), "--", label="Filtre dynamique")
    plt.xlabel("Temps (s)")
    plt.ylabel("Position (°)")
    plt.legend()
    plt.tight_layout()
    plt.savefig("figures/filtrage.png", dpi=150)
    plt.close()


def erreurs_un_bit(n=6):
    N = 2**n
    s = fkm_de_bruijn(2, n)
    s += s[:n - 1]
    position = {tuple(s[i:i + n]): i for i in range(N)}
    erreurs = np.zeros((n, N))
    for i in range(N):
        for b in range(n):
            mot = s[i:i + n]
            mot[b] = 1 - mot[b]
            d = abs(position[tuple(mot)] - i)
            erreurs[b, i] = min(d, N - d) * 360 / N
    plt.figure(figsize=(9, 3.5))
    plt.imshow(erreurs, aspect="auto", cmap="magma_r")
    plt.colorbar(label="Erreur (°)")
    plt.yticks(range(n), [f"Capteur {b + 1}" for b in range(n)])
    plt.xlabel("Position réelle")
    plt.tight_layout()
    plt.savefig("figures/erreurs_1_bit.png", dpi=150)
    plt.close()


if __name__ == "__main__":
    trajectoire()
    erreurs_un_bit()
