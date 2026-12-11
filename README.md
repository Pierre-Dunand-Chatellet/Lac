# Le lac d'Annecy en relief

Le vrai relief du lac d'Annecy en 3D, dans le navigateur. On choisit une plage, un sommet ou un point de vue : la carte s'y rend, et on peut créer l'affiche de ce lieu (lignes de relief ou carte, 3 couleurs, PNG 2700 × 3600).

En ligne : https://dunandchatellet.fr/lac/

- HTML, CSS et JavaScript sans outil de construction, avec [Three.js](https://threejs.org) 0.187 (licence MIT, `assets/three/LICENSE`).
- Relief : IGN, Géoplateforme, `ELEVATION.ELEVATIONGRIDCOVERAGE`, 512 × 512 points, licence ouverte Etalab 2.0. `outils/donnees.py` le convertit en `assets/donnees/relief.bin`.
- Polices Fraunces et Figtree (licence OFL).

Pour l'essayer en local : `python -m http.server` dans ce dossier, puis http://localhost:8000.

Codé avec l'IA, sujet et choix de Pierre Dunand-Chatellet.
