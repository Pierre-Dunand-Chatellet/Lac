"""Prépare les données du lac pour le site.

Entrées (téléchargées le 11/12/2026 sur la Géoplateforme IGN, licence ouverte Etalab 2.0,
emprise EPSG:4326 lat 45.74-45.93, lon 6.05-6.33) :
  relief.bil : ELEVATION.ELEVATIONGRIDCOVERAGE, 512 x 512, float32
  lac.json : contour du lac, WFS BDTOPO_V3:plan_d_eau au point 45.86, 6.17 (téléchargé le 12/12/2026), GeoJSON
Sorties, à placer dans assets/donnees/ : relief.bin (uint16, mètres, 512 x 512)
et contour.json (anneaux de points [lat, lon], un tous les 5 m au moins)

Usage : python outils/donnees.py <relief.bil> <lac.json> <dossier de sortie>
"""
import json
import math
import struct
import sys
from pathlib import Path


N = 512
bil, lac, sortie = sys.argv[1], sys.argv[2], Path(sys.argv[3])
sortie.mkdir(parents=True, exist_ok=True)

brut = Path(bil).read_bytes()
assert len(brut) == N * N * 4, "taille inattendue du relief"
alt = struct.unpack(f"<{N * N}f", brut)
assert all(300 < a < 2500 for a in alt), "altitude hors de la plage du lac d'Annecy"
(sortie / "relief.bin").write_bytes(struct.pack(f"<{N * N}H", *(round(a) for a in alt)))


def contour(geojson):
    (lac,) = geojson["features"]
    anneaux = []
    for polygone in lac["geometry"]["coordinates"]:
        for anneau in polygone:
            garde = []
            for lon, lat, *_ in anneau:
                if not garde or math.hypot((lat - garde[-1][0]) * 111200, (lon - garde[-1][1]) * 77500) >= 5:
                    garde.append([round(lat, 5), round(lon, 5)])
            if len(garde) > 2:
                anneaux.append(garde)
    return anneaux


anneaux = contour(json.loads(Path(lac).read_text(encoding="utf-8")))
(sortie / "contour.json").write_text(json.dumps(anneaux, separators=(",", ":")), encoding="utf-8")

print("min", min(alt), "max", max(alt), "points du contour", sum(map(len, anneaux)))
