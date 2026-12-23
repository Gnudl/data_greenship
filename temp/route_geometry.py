"""Evaluate manual route geometry for GreenShip STEP 2.

This module:
- reads routes whose waypoint order is [longitude, latitude];
- calculates WGS84 geodesic distance in nautical miles;
- samples every route segment at no more than the configured spacing;
- checks whole route segments against Natural Earth land polygons;
- writes a deterministic JSON report.

Natural Earth is used only for research screening, not navigation.
"""

from __future__ import annotations

import argparse
import json
import math
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable

import yaml

from map_domain import read_polygon_rings


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_ROUTES_FILE = PROJECT_ROOT / "data" / "routes" / "manual_routes.json"
DEFAULT_SHAPEFILE = PROJECT_ROOT / "data" / "land" / "ne_10m_land" / "ne_10m_land.shp"
DEFAULT_SCENARIO_FILE = PROJECT_ROOT / "config" / "scenario.yaml"
DEFAULT_OUTPUT_FILE = PROJECT_ROOT / "outputs" / "route_geometry.json"

METRES_PER_NAUTICAL_MILE = 1852.0
WGS84_A_M = 6_378_137.0
WGS84_F = 1.0 / 298.257223563
WGS84_B_M = (1.0 - WGS84_F) * WGS84_A_M
EPSILON = 1e-12

Point = tuple[float, float]  # (longitude, latitude)


def _validate_point(longitude: float, latitude: float) -> Point:
    """Return a validated (longitude, latitude) point."""
    longitude = float(longitude)
    latitude = float(latitude)
    if not math.isfinite(longitude) or not math.isfinite(latitude):
        raise ValueError("Waypoint coordinates must be finite numbers")
    if not -180.0 <= longitude <= 180.0:
        raise ValueError(f"Longitude outside [-180, 180]: {longitude}")
    if not -90.0 <= latitude <= 90.0:
        raise ValueError(f"Latitude outside [-90, 90]: {latitude}")
    return longitude, latitude


def _parse_waypoint(value: Any) -> Point:
    """Accept [lon, lat] or a mapping with longitude/latitude keys."""
    if isinstance(value, dict):
        if "longitude" not in value or "latitude" not in value:
            raise ValueError("Waypoint mapping needs longitude and latitude")
        return _validate_point(value["longitude"], value["latitude"])
    if isinstance(value, (list, tuple)) and len(value) == 2:
        return _validate_point(value[0], value[1])
    raise ValueError(f"Unsupported waypoint format: {value!r}")


def load_routes(path: Path | str = DEFAULT_ROUTES_FILE) -> list[dict[str, Any]]:
    """Load and validate manual routes from JSON."""
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(
            f"Route file not found: {path}. "
            "Create data/routes/manual_routes.json before running this script."
        )

    payload = json.loads(path.read_text(encoding="utf-8"))
    raw_routes = payload.get("routes") if isinstance(payload, dict) else payload
    if not isinstance(raw_routes, list) or not raw_routes:
        raise ValueError("Route JSON must contain a non-empty 'routes' list")

    routes: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for index, raw_route in enumerate(raw_routes, start=1):
        if not isinstance(raw_route, dict):
            raise ValueError(f"Route {index} must be a JSON object")
        route_id = str(raw_route.get("route_id", "")).strip()
        if not route_id:
            raise ValueError(f"Route {index} has no route_id")
        if route_id in seen_ids:
            raise ValueError(f"Duplicate route_id: {route_id}")
        seen_ids.add(route_id)

        raw_waypoints = raw_route.get("waypoints")
        if not isinstance(raw_waypoints, list) or len(raw_waypoints) < 2:
            raise ValueError(f"Route {route_id} needs at least two waypoints")

        routes.append(
            {
                **raw_route,
                "route_id": route_id,
                "name": str(raw_route.get("name", route_id)),
                "waypoints": [_parse_waypoint(point) for point in raw_waypoints],
            }
        )
    return routes


def _haversine_distance_m(start: Point, end: Point) -> float:
    """Stable spherical fallback used only if Vincenty's iteration fails."""
    lon1, lat1 = map(math.radians, start)
    lon2, lat2 = map(math.radians, end)
    delta_lat = lat2 - lat1
    delta_lon = lon2 - lon1
    value = (
        math.sin(delta_lat / 2.0) ** 2
        + math.cos(lat1) * math.cos(lat2) * math.sin(delta_lon / 2.0) ** 2
    )
    return 2.0 * 6_371_008.8 * math.asin(min(1.0, math.sqrt(value)))


def geodesic_distance_m(start: Point, end: Point) -> float:
    """Calculate ellipsoidal distance with Vincenty's WGS84 inverse method."""
    lon1, lat1 = _validate_point(*start)
    lon2, lat2 = _validate_point(*end)
    if lon1 == lon2 and lat1 == lat2:
        return 0.0

    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    reduced1 = math.atan((1.0 - WGS84_F) * math.tan(phi1))
    reduced2 = math.atan((1.0 - WGS84_F) * math.tan(phi2))
    sin_u1, cos_u1 = math.sin(reduced1), math.cos(reduced1)
    sin_u2, cos_u2 = math.sin(reduced2), math.cos(reduced2)
    longitude_difference = math.radians(lon2 - lon1)
    lambda_value = longitude_difference

    for _ in range(200):
        sin_lambda = math.sin(lambda_value)
        cos_lambda = math.cos(lambda_value)
        sin_sigma = math.sqrt(
            (cos_u2 * sin_lambda) ** 2
            + (cos_u1 * sin_u2 - sin_u1 * cos_u2 * cos_lambda) ** 2
        )
        if sin_sigma == 0.0:
            return 0.0
        cos_sigma = sin_u1 * sin_u2 + cos_u1 * cos_u2 * cos_lambda
        sigma = math.atan2(sin_sigma, cos_sigma)
        sin_alpha = cos_u1 * cos_u2 * sin_lambda / sin_sigma
        cos_sq_alpha = 1.0 - sin_alpha**2
        cos_two_sigma_m = (
            cos_sigma - 2.0 * sin_u1 * sin_u2 / cos_sq_alpha
            if cos_sq_alpha > EPSILON
            else 0.0
        )
        coefficient = WGS84_F / 16.0 * cos_sq_alpha * (
            4.0 + WGS84_F * (4.0 - 3.0 * cos_sq_alpha)
        )
        previous_lambda = lambda_value
        lambda_value = longitude_difference + (1.0 - coefficient) * WGS84_F * sin_alpha * (
            sigma
            + coefficient
            * sin_sigma
            * (
                cos_two_sigma_m
                + coefficient
                * cos_sigma
                * (-1.0 + 2.0 * cos_two_sigma_m**2)
            )
        )
        if abs(lambda_value - previous_lambda) <= 1e-12:
            break
    else:
        return _haversine_distance_m(start, end)

    u_sq = cos_sq_alpha * (WGS84_A_M**2 - WGS84_B_M**2) / WGS84_B_M**2
    factor_a = 1.0 + u_sq / 16384.0 * (
        4096.0 + u_sq * (-768.0 + u_sq * (320.0 - 175.0 * u_sq))
    )
    factor_b = u_sq / 1024.0 * (
        256.0 + u_sq * (-128.0 + u_sq * (74.0 - 47.0 * u_sq))
    )
    delta_sigma = factor_b * sin_sigma * (
        cos_two_sigma_m
        + factor_b
        / 4.0
        * (
            cos_sigma * (-1.0 + 2.0 * cos_two_sigma_m**2)
            - factor_b
            / 6.0
            * cos_two_sigma_m
            * (-3.0 + 4.0 * sin_sigma**2)
            * (-3.0 + 4.0 * cos_two_sigma_m**2)
        )
    )
    return WGS84_B_M * factor_a * (sigma - delta_sigma)


def geodesic_distance_nm(start: Point, end: Point) -> float:
    """Return WGS84 geodesic distance in nautical miles."""
    return geodesic_distance_m(start, end) / METRES_PER_NAUTICAL_MILE


def _great_circle_point(start: Point, end: Point, fraction: float) -> Point:
    """Interpolate a point along the short great-circle arc."""
    if fraction <= 0.0:
        return start
    if fraction >= 1.0:
        return end

    lon1, lat1 = map(math.radians, start)
    lon2, lat2 = map(math.radians, end)
    vector1 = (
        math.cos(lat1) * math.cos(lon1),
        math.cos(lat1) * math.sin(lon1),
        math.sin(lat1),
    )
    vector2 = (
        math.cos(lat2) * math.cos(lon2),
        math.cos(lat2) * math.sin(lon2),
        math.sin(lat2),
    )
    dot = max(-1.0, min(1.0, sum(a * b for a, b in zip(vector1, vector2))))
    angle = math.acos(dot)
    if angle < EPSILON:
        return start
    sin_angle = math.sin(angle)
    weight1 = math.sin((1.0 - fraction) * angle) / sin_angle
    weight2 = math.sin(fraction * angle) / sin_angle
    x = weight1 * vector1[0] + weight2 * vector2[0]
    y = weight1 * vector1[1] + weight2 * vector2[1]
    z = weight1 * vector1[2] + weight2 * vector2[2]
    longitude = math.degrees(math.atan2(y, x))
    latitude = math.degrees(math.atan2(z, math.hypot(x, y)))
    return longitude, latitude


def sample_segment(start: Point, end: Point, maximum_spacing_nm: float = 5.0) -> list[Point]:
    """Sample a segment so every consecutive WGS84 gap is <= the limit."""
    if maximum_spacing_nm <= 0.0:
        raise ValueError("maximum_spacing_nm must be greater than zero")
    start = _validate_point(*start)
    end = _validate_point(*end)
    distance_nm = geodesic_distance_nm(start, end)
    interval_count = max(1, math.ceil(distance_nm / maximum_spacing_nm))

    # Great-circle interpolation is extremely close over short marine segments.
    # Recheck with WGS84 and add intervals if ellipsoidal gaps exceed the limit.
    while True:
        points = [
            _great_circle_point(start, end, index / interval_count)
            for index in range(interval_count + 1)
        ]
        largest_gap = max(
            geodesic_distance_nm(first, second)
            for first, second in zip(points, points[1:])
        )
        if largest_gap <= maximum_spacing_nm + 1e-9:
            return points
        interval_count += 1


def sample_route(waypoints: Iterable[Point], maximum_spacing_nm: float = 5.0) -> list[Point]:
    """Sample every segment while keeping shared waypoints only once."""
    points = list(waypoints)
    if len(points) < 2:
        raise ValueError("A route needs at least two waypoints")
    sampled: list[Point] = []
    for index, (start, end) in enumerate(zip(points, points[1:])):
        segment_points = sample_segment(start, end, maximum_spacing_nm)
        sampled.extend(segment_points if index == 0 else segment_points[1:])
    return sampled


def route_distance_nm(waypoints: Iterable[Point]) -> float:
    """Sum geodesic distances for all original route segments."""
    points = list(waypoints)
    return sum(
        geodesic_distance_nm(start, end)
        for start, end in zip(points, points[1:])
    )


def _ring_bbox(ring: list[Point]) -> tuple[float, float, float, float]:
    longitudes = [point[0] for point in ring]
    latitudes = [point[1] for point in ring]
    return min(longitudes), max(longitudes), min(latitudes), max(latitudes)


def _bbox_overlaps(
    first: tuple[float, float, float, float],
    second: tuple[float, float, float, float],
) -> bool:
    return not (
        first[1] < second[0]
        or first[0] > second[1]
        or first[3] < second[2]
        or first[2] > second[3]
    )


def _point_in_ring(point: Point, ring: list[Point]) -> bool:
    longitude, latitude = point
    inside = False
    previous_x, previous_y = ring[-1]
    for current_x, current_y in ring:
        crosses = (current_y > latitude) != (previous_y > latitude)
        if crosses:
            crossing_x = (
                (previous_x - current_x)
                * (latitude - current_y)
                / (previous_y - current_y)
                + current_x
            )
            if longitude < crossing_x:
                inside = not inside
        previous_x, previous_y = current_x, current_y
    return inside


def _orientation(first: Point, second: Point, third: Point) -> float:
    return (second[0] - first[0]) * (third[1] - first[1]) - (
        second[1] - first[1]
    ) * (third[0] - first[0])


def _on_segment(first: Point, point: Point, second: Point) -> bool:
    return (
        min(first[0], second[0]) - EPSILON <= point[0] <= max(first[0], second[0]) + EPSILON
        and min(first[1], second[1]) - EPSILON <= point[1] <= max(first[1], second[1]) + EPSILON
        and abs(_orientation(first, second, point)) <= EPSILON
    )


def _segments_intersect(first_start: Point, first_end: Point, second_start: Point, second_end: Point) -> bool:
    o1 = _orientation(first_start, first_end, second_start)
    o2 = _orientation(first_start, first_end, second_end)
    o3 = _orientation(second_start, second_end, first_start)
    o4 = _orientation(second_start, second_end, first_end)
    if ((o1 > EPSILON and o2 < -EPSILON) or (o1 < -EPSILON and o2 > EPSILON)) and (
        (o3 > EPSILON and o4 < -EPSILON) or (o3 < -EPSILON and o4 > EPSILON)
    ):
        return True
    return (
        (abs(o1) <= EPSILON and _on_segment(first_start, second_start, first_end))
        or (abs(o2) <= EPSILON and _on_segment(first_start, second_end, first_end))
        or (abs(o3) <= EPSILON and _on_segment(second_start, first_start, second_end))
        or (abs(o4) <= EPSILON and _on_segment(second_start, first_end, second_end))
    )


@dataclass(frozen=True)
class LandMask:
    """Natural Earth rings plus bounding boxes for fast screening."""

    rings: list[list[Point]]
    bounding_boxes: list[tuple[float, float, float, float]]

    @classmethod
    def from_shapefile(cls, path: Path | str = DEFAULT_SHAPEFILE) -> "LandMask":
        path = Path(path)
        if not path.exists():
            raise FileNotFoundError(f"Land shapefile not found: {path}")
        rings = read_polygon_rings(path)
        return cls(rings=rings, bounding_boxes=[_ring_bbox(ring) for ring in rings])

    def contains(self, point: Point) -> bool:
        longitude, latitude = point
        containing_ring_count = 0
        for ring, bbox in zip(self.rings, self.bounding_boxes):
            if bbox[0] <= longitude <= bbox[1] and bbox[2] <= latitude <= bbox[3]:
                containing_ring_count += int(_point_in_ring(point, ring))
        return containing_ring_count % 2 == 1

    def segment_intersects_land(self, start: Point, end: Point) -> bool:
        # Endpoints and midpoint detect a segment that lies wholly within land.
        midpoint = _great_circle_point(start, end, 0.5)
        if self.contains(start) or self.contains(midpoint) or self.contains(end):
            return True

        segment_bbox = (
            min(start[0], end[0]),
            max(start[0], end[0]),
            min(start[1], end[1]),
            max(start[1], end[1]),
        )
        for ring, bbox in zip(self.rings, self.bounding_boxes):
            if not _bbox_overlaps(segment_bbox, bbox):
                continue
            closed_ring = zip(ring, ring[1:] + ring[:1])
            if any(_segments_intersect(start, end, edge_start, edge_end) for edge_start, edge_end in closed_ring):
                return True
        return False


def check_route_land_intersection(
    waypoints: Iterable[Point],
    land_mask: LandMask,
    maximum_spacing_nm: float = 5.0,
) -> tuple[bool, list[int]]:
    """Check every sampled subsegment and return violating original segments."""
    points = list(waypoints)
    violating_segments: list[int] = []
    for index, (start, end) in enumerate(zip(points, points[1:]), start=1):
        samples = sample_segment(start, end, maximum_spacing_nm)
        if any(
            land_mask.segment_intersects_land(first, second)
            for first, second in zip(samples, samples[1:])
        ):
            violating_segments.append(index)
    return bool(violating_segments), violating_segments


def evaluate_route_geometry(
    route: dict[str, Any], land_mask: LandMask, maximum_spacing_nm: float = 5.0
) -> dict[str, Any]:
    """Calculate deterministic geometry diagnostics for one route."""
    waypoints: list[Point] = route["waypoints"]
    sampled = sample_route(waypoints, maximum_spacing_nm)
    sample_gaps = [
        geodesic_distance_nm(start, end)
        for start, end in zip(sampled, sampled[1:])
    ]
    crosses_land, violating_segments = check_route_land_intersection(
        waypoints, land_mask, maximum_spacing_nm
    )
    return {
        "route_id": route["route_id"],
        "name": route["name"],
        "waypoint_count": len(waypoints),
        "segment_count": len(waypoints) - 1,
        "distance_nm": round(route_distance_nm(waypoints), 6),
        "sample_count": len(sampled),
        "maximum_sample_gap_nm": round(max(sample_gaps, default=0.0), 6),
        "spacing_limit_nm": maximum_spacing_nm,
        "spacing_valid": all(gap <= maximum_spacing_nm + 1e-9 for gap in sample_gaps),
        "crosses_land": crosses_land,
        "land_violating_segments": violating_segments,
    }


def _configured_spacing(path: Path = DEFAULT_SCENARIO_FILE) -> float:
    scenario = yaml.safe_load(path.read_text(encoding="utf-8"))
    return float(scenario["route_sampling"]["maximum_spacing_nm"])


def build_report(
    routes_file: Path | str = DEFAULT_ROUTES_FILE,
    shapefile: Path | str = DEFAULT_SHAPEFILE,
    maximum_spacing_nm: float | None = None,
) -> dict[str, Any]:
    """Evaluate all routes and return a serializable report."""
    spacing = _configured_spacing() if maximum_spacing_nm is None else maximum_spacing_nm
    routes = load_routes(routes_file)
    land_mask = LandMask.from_shapefile(shapefile)
    return {
        "coordinate_order": ["longitude", "latitude"],
        "distance_method": "Vincenty inverse on WGS84 ellipsoid",
        "distance_unit": "nautical_mile",
        "maximum_spacing_nm": spacing,
        "land_source": "Natural Earth Land 1:10m version 5.1.1",
        "usage_note": "Research screening only; not suitable for navigation.",
        "routes": [
            evaluate_route_geometry(route, land_mask, spacing) for route in routes
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--routes", type=Path, default=DEFAULT_ROUTES_FILE)
    parser.add_argument("--land", type=Path, default=DEFAULT_SHAPEFILE)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT_FILE)
    parser.add_argument("--maximum-spacing-nm", type=float, default=None)
    args = parser.parse_args()

    report = build_report(args.routes, args.land, args.maximum_spacing_nm)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(json.dumps(report, indent=2, ensure_ascii=False))
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
