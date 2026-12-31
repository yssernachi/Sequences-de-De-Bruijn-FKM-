# Séquences de De Bruijn pour un codeur de position absolu

Comment connaître la position d’un rotor dès la mise sous tension, avec une seule piste ?

## Principe
Une séquence de De Bruijn d’ordre n contient chaque mot binaire de n bits exactement une fois (mot circulaire). Gravée sur un disque et lue par n capteurs, chaque fenêtre lue désigne une position unique parmi 2ⁿ.

L’algorithme FKM la construit en concaténant, dans l’ordre lexicographique, les mots de Lyndon dont la longueur divise n, sans stocker le graphe de De Bruijn.

## Le problème : une erreur d’un bit
Un seul capteur défaillant peut donner une position très éloignée de la vraie (ici n = 6) :

![Erreurs dues à un bit faux](figures/erreurs_1_bit.png)

## La solution : un filtre cinématique
Le moteur a une vitesse bornée : on rejette tout saut supérieur à ω_max·Δt (plus une marge de 1,5 pas) et on garde la position précédente.

![Effet du filtre](figures/filtrage.png)

Dans la simulation (n = 8, probabilité d’erreur 0,01), l’erreur maximale passe d’environ 170° à 1,5°.

## Utilisation
```bash
pip install numpy matplotlib
python src/fkm.py
python src/simulation.py
python src/figures.py
python tests/test_fkm.py
python tests/test_modules.py
python src/etude.py      # compare les filtres, écrit resultats.csv
```

## Limites
- Résultats obtenus en simulation, avec une réponse moteur simplifiée.
- `fkm.py` garde toute la séquence en mémoire ; `fkm_flux` (dans `generation.py`) la produit en O(n). La table de décodage de `codeur.py` reste en O(2ⁿ).

Auteur : Yasser Nachi
