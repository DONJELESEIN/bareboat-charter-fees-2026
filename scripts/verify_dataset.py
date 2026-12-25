#!/usr/bin/env python3
"""Verify integrity and summarize the BareboatCost 2026-2027 open dataset.

Zero external dependencies (Python 3.9+ stdlib only).
"""

from __future__ import annotations

import csv
import json
import pathlib
import sys


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    json_path = root / "data" / "bareboat-cost-index-2026.json"
    csv_path = root / "data" / "bareboat-cost-index-2026.csv"

    with json_path.open(encoding="utf-8") as fh:
        data = json.load(fh)

    with csv_path.open(encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))

    grounds = data["sailing_grounds"]
    vs_pairs = data["vs_pairs"]

    assert len(grounds) == 10, f"Expected 10 sailing grounds, got {len(grounds)}"
    assert len(rows) == 10, f"Expected 10 CSV rows, got {len(rows)}"
    assert len(vs_pairs) == 6, f"Expected 6 vs_pairs, got {len(vs_pairs)}"

    csv_by_id = {row["ground_id"]: row for row in rows}
    print(f"Dataset version : {data['meta']['dataset_version']}")
    print(f"Verified date   : {data['meta']['verified_date']}")
    print(f"Sailing grounds : {len(grounds)} | Head-to-head comparisons: {len(vs_pairs)}\n")
    print(f"{'Ground':<26} {'Base EUR':>9} {'Extras':>8} {'All-In':>9} {'Per Pax':>8} {'Markup':>8}")
    print("-" * 74)

    for g in grounds:
        gid = g["id"]
        assert gid in csv_by_id, f"Missing {gid} in CSV"
        ex = g["true_all_in_summary_example_eur"]
        base = ex["advertised_base_eur"]
        extras = ex["hidden_extras_total_eur"]
        all_in = ex["true_all_in_eur"]
        assert base + extras == all_in, (
            f"Sum mismatch for {gid}: {base} + {extras} != {all_in}"
        )
        csv_row = csv_by_id[gid]
        assert int(csv_row["example_true_all_in_eur"]) == all_in, (
            f"JSON/CSV mismatch for {gid}: {all_in} vs {csv_row['example_true_all_in_eur']}"
        )
        print(
            f"{g['short_name']:<26} {base:>9,} {extras:>8,} {all_in:>9,} "
            f"{ex['per_person_eur']:>8,} {ex['hidden_markup_pct']:>7.1f}%"
        )

    for vp in vs_pairs:
        for opt_key in ("option_a", "option_b"):
            opt = vp[opt_key]
            parts = (
                opt["advertised_base_eur"]
                + opt["mandatory_extras_and_waiver_eur"]
                + opt["statutory_taxes_eur"]
                + opt["moorings_and_marinas_eur"]
                + opt["fuel_and_utilities_eur"]
                + opt.get("skipper_all_in_eur", 0)
            )
            assert parts == opt["true_all_in_eur"], (
                f"vs_pair sum mismatch in {vp['id']} ({opt_key}): "
                f"{parts} != {opt['true_all_in_eur']}"
            )

    print("\nOK: All 10 sailing grounds, CSV parity checks, and 6 comparison sums verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
