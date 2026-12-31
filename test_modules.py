import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
from codeur import Codeur
from fkm import fkm_de_bruijn
from generation import est_de_bruijn, fkm_flux, hierholzer

for k in (2, 3, 4):
    for n in range(2, 7):
        assert list(fkm_flux(k, n)) == fkm_de_bruijn(k, n)
        assert est_de_bruijn(hierholzer(k, n), k, n)

codeur = Codeur(8)
assert all(codeur.decoder(codeur.lire(i)) == i for i in range(codeur.N))
print("Tous les tests passent")
