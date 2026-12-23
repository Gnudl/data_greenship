from pathlib import Path
import sys

import matplotlib.pyplot as plt

SRC = Path(r"C:\Users\Admin\OneDrive\Desktop\GreenShip_STEP2\src")
sys.path.insert(0, str(SRC))
from map_domain import read_polygon_rings, overlaps_domain

shp = Path(r"C:\Users\Admin\OneDrive\Desktop\GreenShip_STEP2\data\land\ne_10m_land\ne_10m_land.shp")
rings = read_polygon_rings(shp)
west, east, south, north = 106.8, 107.9, 10.0, 10.7
fig, ax = plt.subplots(figsize=(12, 8))
for ring in rings:
    if overlaps_domain(ring, west, east, south, north):
        ax.fill([p[0] for p in ring], [p[1] for p in ring], facecolor="#d9c8a9", edgecolor="black", linewidth=0.5)
ax.scatter([107.08], [10.42], color="red", s=60)
ax.set_xlim(west, east)
ax.set_ylim(south, north)
ax.set_aspect("equal")
ax.grid()
fig.savefig(r"C:\Users\Admin\OneDrive\Desktop\Bao_Cao_NCKH\temp\destination_zoom.png", dpi=180, bbox_inches="tight")
