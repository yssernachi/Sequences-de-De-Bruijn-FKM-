"""Modèle d'un codeur absolu à piste unique."""
from generation import fkm_flux


class Codeur:
    def __init__(self, n):
        self.n = n
        self.N = 2**n
        self.piste = list(fkm_flux(2, n))
        circulaire = self.piste + self.piste[:n - 1]
        self.table = {self._entier(circulaire[i:i + n]): i for i in range(self.N)}

    @staticmethod
    def _entier(bits):
        valeur = 0
        for b in bits:
            valeur = (valeur << 1) | b
        return valeur

    @property
    def pas(self):
        """Résolution angulaire en degrés."""
        return 360.0 / self.N

    def lire(self, position):
        """Mot de n bits vu par les capteurs à une position donnée."""
        return [self.piste[(position + i) % self.N] for i in range(self.n)]

    def decoder(self, mot):
        return self.table[self._entier(mot)]
