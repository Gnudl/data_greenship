"""Tests for manual routes, WGS84 distance, sampling, and land screening."""

from __future__ import annotations

import json
from pathlib import Path
import sys

import pytest


PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from route_geometry import (
    DEFAULT_ROUTES_FILE,
    build_report,
    geodesic_distance_nm,
    load_routes,
    route_distance_nm,
    sample_route,
    sample_segment,
)


@pytest.fixture(scope="module")
def routes():
    return load_routes(DEFAULT_ROUTES_FILE)


@pytest.fixture(scope="module")
def geometry_report():
    # Natural Earth is loaded once because full segment screening is relatively expensive.
    return build_report()


def test_exactly_three_manual_routes_exist(routes):
    assert [route["route_id"] for route in routes] == ["R01", "R02", "R03"]


def test_every_route_has_at_least_two_waypoints(routes):
    assert all(len(route["waypoints"]) >= 2 for route in routes)


def test_all_routes_share_origin_and_destination(routes):
    origins = {route["waypoints"][0] for route in routes}
    destinations = {route["waypoints"][-1] for route in routes}
    assert origins == {(106.8333, 20.6667)}
    assert destinations == {(107.08, 10.42)}


def test_all_coordinates_are_in_valid_ranges(routes):
    for route in routes:
        for longitude, latitude in route["waypoints"]:
            assert -180.0 <= longitude <= 180.0
            assert -90.0 <= latitude <= 90.0


def test_one_degree_at_equator_is_about_sixty_nautical_miles():
    distance_nm = geodesic_distance_nm((0.0, 0.0), (1.0, 0.0))
    assert distance_nm == pytest.approx(60.1077, abs=0.001)


def test_every_route_has_positive_distance(routes):
    assert all(route_distance_nm(route["waypoints"]) > 0.0 for route in routes)


def test_segment_sampling_never_exceeds_five_nautical_miles(routes):
    for route in routes:
        sampled = sample_route(route["waypoints"], maximum_spacing_nm=5.0)
        gaps = [
            geodesic_distance_nm(first, second)
            for first, second in zip(sampled, sampled[1:])
        ]
        assert max(gaps) <= 5.0 + 1e-9


def test_sampling_preserves_segment_endpoints():
    start = (110.2, 15.0)
    end = (110.2, 13.5)
    sampled = sample_segment(start, end, maximum_spacing_nm=5.0)
    assert sampled[0] == start
    assert sampled[-1] == end


def test_expected_land_classification(geometry_report):
    results = {item["route_id"]: item for item in geometry_report["routes"]}
    assert results["R01"]["crosses_land"] is False
    assert results["R02"]["crosses_land"] is True
    assert results["R02"]["land_violating_segments"]
    assert results["R03"]["crosses_land"] is False


def test_r03_is_an_alternative_not_claimed_as_shortest(geometry_report):
    results = {item["route_id"]: item for item in geometry_report["routes"]}
    assert results["R03"]["distance_nm"] > results["R01"]["distance_nm"]


def test_invalid_longitude_is_rejected(tmp_path):
    invalid_file = tmp_path / "invalid_routes.json"
    invalid_file.write_text(
        json.dumps(
            {
                "routes": [
                    {
                        "route_id": "BAD",
                        "waypoints": [[181.0, 10.0], [107.0, 11.0]],
                    }
                ]
            }
        ),
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="Longitude outside"):
        load_routes(invalid_file)
