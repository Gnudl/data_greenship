"""Draw the three STEP 2 manual routes over Natural Earth land."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import yaml

from map_domain import overlaps_domain, read_polygon_rings
from route_geometry import DEFAULT_ROUTES_FILE, DEFAULT_SHAPEFILE, load_routes


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SCENARIO_FILE = PROJECT_ROOT / "config" / "scenario.yaml"
OUTPUT_FILE = PROJECT_ROOT / "outputs" / "maps" / "manual_routes.png"


def main() -> None:
    routes = load_routes(DEFAULT_ROUTES_FILE)
    rings = read_polygon_rings(DEFAULT_SHAPEFILE)
    scenario = yaml.safe_load(SCENARIO_FILE.read_text(encoding="utf-8"))
    domain = scenario["data_contract"]["bounding_box"]
    west, east = float(domain["west"]), float(domain["east"])
    south, north = float(domain["south"]), float(domain["north"])

    styles = {
        "R01": {"color": "#1565c0", "linestyle": "-", "label": "R01 baseline candidate"},
        "R02": {"color": "#c62828", "linestyle": "--", "label": "R02 deliberate land crossing"},
        "R03": {"color": "#2e7d32", "linestyle": "-.", "label": "R03 offshore alternative"},
    }

    fig, ax = plt.subplots(figsize=(8.5, 10))
    ax.set_facecolor("#dbeef7")
    for ring in rings:
        if overlaps_domain(ring, west, east, south, north):
            ax.fill(
                [point[0] for point in ring],
                [point[1] for point in ring],
                facecolor="#d9c8a9",
                edgecolor="#6f604a",
                linewidth=0.4,
                zorder=1,
            )

    for route in routes:
        style = styles.get(
            route["route_id"],
            {"color": "#555555", "linestyle": "-", "label": route["route_id"]},
        )
        longitudes = [point[0] for point in route["waypoints"]]
        latitudes = [point[1] for point in route["waypoints"]]
        ax.plot(
            longitudes,
            latitudes,
            color=style["color"],
            linestyle=style["linestyle"],
            linewidth=2.0,
            marker="o",
            markersize=3.5,
            label=style["label"],
            zorder=3,
        )

    origin = routes[0]["waypoints"][0]
    destination = routes[0]["waypoints"][-1]
    ax.scatter(
        [origin[0], destination[0]],
        [origin[1], destination[1]],
        color=["#6a1b9a", "#ef6c00"],
        edgecolor="white",
        linewidth=0.8,
        s=75,
        zorder=4,
    )
    ax.annotate("Hai Phong approach", origin, xytext=(7, 7), textcoords="offset points")
    ax.annotate("Cai Mep approach", destination, xytext=(7, -16), textcoords="offset points")

    ax.set_xlim(west, east)
    ax.set_ylim(south, north)
    ax.set_xlabel("Longitude (degrees east)")
    ax.set_ylabel("Latitude (degrees north)")
    ax.set_title("STEP 2 manual route candidates")
    ax.grid(color="white", linewidth=0.7, alpha=0.85)
    ax.legend(loc="upper right")
    fig.text(
        0.01,
        0.01,
        "Manual research routes; R02 is intentionally invalid; not for navigation.",
        fontsize=8.5,
    )
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUTPUT_FILE, dpi=180, bbox_inches="tight")
    plt.close(fig)
    print(f"Wrote {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
