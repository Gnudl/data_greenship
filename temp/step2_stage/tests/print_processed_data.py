"""Print normalized NetCDF data as terminal tables.

Examples:
    python tests/print_processed_data.py --rows 20
    python tests/print_processed_data.py --file currents --all

The --all option can print hundreds of thousands of rows and should only be
used when a complete terminal dump is explicitly required.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd
import xarray as xr


PROJECT_ROOT = Path(__file__).resolve().parents[1]
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"

FILES = {
    "wind": PROCESSED_DIR / "wind.nc",
    "waves": PROCESSED_DIR / "waves.nc",
    "currents": PROCESSED_DIR / "currents.nc",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Print normalized STEP 2 NetCDF files as complete tables."
    )
    parser.add_argument(
        "--file",
        choices=("all", "wind", "waves", "currents"),
        default="all",
        help="Select one processed file or all three (default: all).",
    )
    parser.add_argument(
        "--rows",
        type=int,
        default=20,
        help="Rows printed per file when --all is not used (default: 20).",
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Print every row, including rows containing NaN.",
    )
    return parser.parse_args()


def dataset_table(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(
            f"Missing {path}. Run src/normalize_data.py first."
        )
    with xr.open_dataset(path) as dataset:
        # Loading before closing the file ensures the returned table owns data.
        frame = dataset.to_dataframe().reset_index()

    preferred = [
        name
        for name in ("time", "latitude", "longitude", "u10", "v10", "swh", "uo", "vo")
        if name in frame.columns
    ]
    remaining = [name for name in frame.columns if name not in preferred]
    return frame[preferred + remaining]


def print_table(name: str, path: Path, rows: int, print_all: bool) -> None:
    frame = dataset_table(path)
    selected = frame if print_all else frame.head(rows)
    print("=" * 100)
    print(f"DATASET       : {name}")
    print(f"FILE          : {path}")
    print(f"TOTAL ROWS    : {len(frame)}")
    print(f"PRINTED ROWS  : {len(selected)}")
    print(f"COLUMNS       : {list(frame.columns)}")
    print("-" * 100)
    print(selected.to_string(index=False, na_rep="NaN"))


def main() -> None:
    args = parse_args()
    if args.rows <= 0:
        raise ValueError("--rows must be greater than zero")

    selected_files = FILES if args.file == "all" else {args.file: FILES[args.file]}
    for name, path in selected_files.items():
        print_table(name, path, args.rows, args.all)

    print("=" * 100)
    if args.all:
        print("Complete table output finished.")
    else:
        print("Preview finished. Add --all to print every row.")


if __name__ == "__main__":
    main()
