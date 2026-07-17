"""Recommend VDI pool capacity from peak usage and a headroom target."""

from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pools_file", type=Path)
    parser.add_argument("--headroom", type=float, default=20.0)
    args = parser.parse_args()
    if args.headroom < 0:
        raise SystemExit("Headroom cannot be negative.")

    with args.pools_file.open(encoding="utf-8", newline="") as file:
        pools = list(csv.DictReader(file))

    print(f"VDI capacity plan with {args.headroom:.0f}% headroom")
    for pool in pools:
        current = int(pool["current_desktops"])
        peak = int(pool["peak_concurrent_sessions"])
        target = math.ceil(peak * (1 + args.headroom / 100))
        change = target - current
        utilization = peak / current if current else 1.0
        action = "ADD" if change > 0 else "REVIEW REMOVAL" if change < -2 else "HOLD"
        print(
            f"- {pool['pool_name']}: peak={peak}, current={current}, "
            f"utilization={utilization:.0%}, target={target}, action={action} {abs(change) if change else ''}"
        )


if __name__ == "__main__":
    main()
