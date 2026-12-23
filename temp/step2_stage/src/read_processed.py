"""Read and display the three normalized STEP 2 NetCDF files."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import xarray as xr


PROJECT_ROOT = Path(__file__).resolve().parents[1]
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"

FILES = (
    PROCESSED_DIR / "wind.nc",
    PROCESSED_DIR / "waves.nc",
    PROCESSED_DIR / "currents.nc",
)


def utc_text(value) -> str:
    timestamp = pd.Timestamp(value)
    if timestamp.tzinfo is None:
        timestamp = timestamp.tz_localize("UTC")
    else:
        timestamp = timestamp.tz_convert("UTC")
    return timestamp.isoformat().replace("+00:00", "Z")


def read_file(path: Path) -> None:
    if not path.exists():
        raise FileNotFoundError(
            f"Missing {path}. Run src/normalize_data.py first."
        )

    with xr.open_dataset(path) as dataset:
        print("=" * 78)
        print(f"FILE       : {path.name}")
        print(f"PATH       : {path}")
        print(f"DIMENSIONS : {dict(dataset.sizes)}")
        print(f"COORDS     : {list(dataset.coords)}")
        print(
            "TIME UTC   : "
            f"{utc_text(dataset.time.values[0])} -> "
            f"{utc_text(dataset.time.values[-1])}"
        )
        print(
            "LATITUDE   : "
            f"{float(dataset.latitude.min()):.6f} -> "
            f"{float(dataset.latitude.max()):.6f}"
        )
        print(
            "LONGITUDE  : "
            f"{float(dataset.longitude.min()):.6f} -> "
            f"{float(dataset.longitude.max()):.6f}"
        )
        if "selected_surface_depth_m" in dataset.attrs:
            print(f"DEPTH      : {dataset.attrs['selected_surface_depth_m']} m")

        print("VARIABLES:")
        for name, data in dataset.data_vars.items():
            values = np.asarray(data.values)
            finite = np.isfinite(values)
            missing_count = int(values.size - finite.sum())
            missing_percent = 100.0 * missing_count / values.size
            minimum = float(np.nanmin(values)) if finite.any() else None
            maximum = float(np.nanmax(values)) if finite.any() else None
            print(f"  - {name}")
            print(f"      dims             : {data.dims}")
            print(f"      shape            : {data.shape}")
            print(f"      unit             : {data.attrs.get('units', 'UNKNOWN')}")
            print(f"      original unit    : {data.attrs.get('original_units', 'UNKNOWN')}")
            print(f"      min / max        : {minimum} / {maximum}")
            print(f"      missing          : {missing_count}/{values.size} ({missing_percent:.2f}%)")


def main() -> None:
    for file_path in FILES:
        read_file(file_path)
    print("=" * 78)
    print("Successfully read all 3 normalized data files.")


if __name__ == "__main__":
    main()
