import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
from fkm import fkm_de_bruijn

for k in (2, 3, 4):
    for n in range(2, 7):
        s = fkm_de_bruijn(k, n)
        mots = {tuple((s + s[:n - 1])[i:i + n]) for i in range(len(s))}
        assert len(s) == len(mots) == k**n

print("Tous les tests passent")
