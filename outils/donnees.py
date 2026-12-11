"""Prépare les données du lac pour le site.

Entrées (téléchargées le 11/12/2026 sur la Géoplateforme IGN, licence ouverte Etalab 2.0,
emprise EPSG:4326 lat 45.74-45.93, lon 6.05-6.33) :
  relief.bil : ELEVATION.ELEVATIONGRIDCOVERAGE, 512 x 512, float32
Sortie : relief.bin (uint16, mètres, 512 x 512), à placer dans assets/donnees/

Usage : python outils/donnees.py <relief.bil> <dossier de sortie>
"""
import struct
import sys
from pathlib import Path


N = 512
bil, sortie = sys.argv[1], Path(sys.argv[2])
sortie.mkdir(parents=True, exist_ok=True)

brut = Path(bil).read_bytes()
assert len(brut) == N * N * 4, "taille inattendue du relief"
alt = struct.unpack(f"<{N * N}f", brut)
assert all(300 < a < 2500 for a in alt), "altitude hors de la plage du lac d'Annecy"
(sortie / "relief.bin").write_bytes(struct.pack(f"<{N * N}H", *(round(a) for a in alt)))

print("min", min(alt), "max", max(alt))
