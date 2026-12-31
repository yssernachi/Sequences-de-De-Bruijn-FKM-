import numpy as np


def simulate_system(n=8, p_bit=1e-3, omega_max_deg=300.0, dt=1e-3, T=1.5):
    N = 2**n
    step_rad = 2.0 * np.pi / N
    omega_max = np.deg2rad(omega_max_deg)
    t = np.arange(0.0, T, dt)

    # Réponse indicielle du moteur CC
    omega_nom = np.deg2rad(250.0)
    tau = 0.15
    theta_true = omega_nom * (t + tau * (np.exp(-t / tau) - 1.0))
    idx_true = np.floor((theta_true / (2.0 * np.pi)) * N).astype(int) % N

    # Erreurs de lecture : position aléatoire avec probabilité p_bit
    rng = np.random.default_rng(seed=42)
    erreurs = rng.random(len(t)) < p_bit
    idx_meas = idx_true.copy()
    idx_meas[erreurs] = rng.integers(0, N, size=np.sum(erreurs))
    theta_meas = np.unwrap(idx_meas * step_rad)

    # Filtre dynamique : rejet des sauts non physiques
    theta_filt = np.zeros_like(theta_meas)
    theta_filt[0] = theta_meas[0]
    dtheta_max = omega_max * dt + 1.5 * step_rad
    for k in range(1, len(theta_meas)):
        if abs(theta_meas[k] - theta_filt[k - 1]) <= dtheta_max:
            theta_filt[k] = theta_meas[k]
        else:
            theta_filt[k] = theta_filt[k - 1]

    return t, theta_true, theta_meas, theta_filt


if __name__ == "__main__":
    t, vrai, mesure, filtre = simulate_system(p_bit=0.01)
    for nom, x in (("brute", mesure), ("filtrée", filtre)):
        print(nom, "erreur max (deg) :", np.rad2deg(np.max(np.abs(x - vrai))))
