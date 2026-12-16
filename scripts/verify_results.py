#!/usr/bin/env python3
"""Verify committed results and, optionally, the complete research archive."""

import argparse
from collections import Counter, defaultdict
import csv
from hashlib import file_digest
import json
from math import isclose
from pathlib import Path, PurePosixPath
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
RULES = {"risk", "national", "local"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def csv_rows(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def check_notebooks():
    for path in sorted((ROOT / "notebooks").glob("*.ipynb")):
        notebook = json.loads(path.read_text(encoding="utf-8"))
        require(notebook["nbformat"] == 4, f"Unexpected notebook format in {path.name}")
        for index, cell in enumerate(notebook["cells"]):
            if cell["cell_type"] == "code":
                compile("".join(cell["source"]), f"{path.name}:cell {index}", "exec")
                require(all(output.get("output_type") != "error" for output in cell["outputs"]),
                        f"Archived execution error in {path.name} cell {index}")


def check_watchlists():
    summary = csv_rows(RESULTS / "tables/Table_3_1_primary_policy_comparison.csv")
    events = csv_rows(RESULTS / "predictions/event_watchlist_ledger.csv")
    quarters = csv_rows(RESULTS / "predictions/quarterly_watchlist_ledger.csv")
    config = json.loads((RESULTS / "metadata/run_config.json").read_text())
    capacity = config["K"]
    event_keys = {(r["period"], r["cert"], r["rule"]) for r in events}
    require(len(event_keys) == len(events), "Duplicate failure rows in the event ledger")

    grouped = defaultdict(list)
    for row in events:
        if row["flagged"] == "True":
            require(row["eligible"] == "True" and 91 <= float(row["lead_days"]) <= 365,
                    f"Invalid actionable alert for certificate {row['cert']}")
        if row["eligible"] == "True":
            grouped[row["period"], row["rule"]].append(row)

    require(set(grouped) == {(r["period"], r["rule"]) for r in summary},
            "Primary table and event ledger have different period-policy groups")
    for row in summary:
        key = row["period"], row["rule"]
        eligible = grouped[key]
        flagged = [event for event in eligible if event["flagged"] == "True"]
        require(len(eligible) == int(row["eligible_failures"]), f"Eligible count differs for {key}")
        require(len(flagged) == int(row["failures_flagged"]), f"Flagged count differs for {key}")
        require(isclose(len(flagged) / len(eligible), float(row["failure_recall"])),
                f"Failure recall differs for {key}")
        exposure = sum(float(event["local"]) for event in eligible)
        covered = sum(float(event["local"]) for event in flagged)
        require(isclose(exposure, float(row["exposure_denominator"])), f"Exposure denominator differs for {key}")
        require(isclose(covered / exposure, float(row["exposure_recall"])),
                f"Exposure recall differs for {key}")

    counts = Counter((row["review_date"], row["rule"]) for row in quarters)
    dates = {row["review_date"] for row in quarters}
    require(set(counts) == {(date, rule) for date in dates for rule in RULES},
            "A review date is missing a primary policy")
    require(all(n == capacity for n in counts.values()), "A watchlist has the wrong capacity")
    require(len({(r["review_date"], r["rule"], r["cert"]) for r in quarters}) == len(quarters),
            "Duplicate bank assignments in a primary watchlist")
    print(f"Verified {len(summary)} primary summary rows and {len(dates)} review dates at {capacity} slots.")


def check_archive(path):
    with ZipFile(path) as archive:
        members = archive.infolist()
        by_name = {item.filename: item for item in members}
        require(len(members) == len(by_name), "Duplicate results archive members")
        for name in by_name:
            member = PurePosixPath(name)
            require(not member.is_absolute() and ".." not in member.parts and "\\" not in name
                    and ":" not in name, f"Invalid archive member path: {name}")
        manifest_name = "metadata/output_manifest.json"
        manifest = json.loads(archive.read(manifest_name))
        entries = {item["path"]: item for item in manifest}
        require(len(entries) == len(manifest), "Duplicate manifest entries")
        require(set(entries) == set(by_name) - {manifest_name}, "Archive contents differ from the manifest")
        for name, entry in entries.items():
            require(by_name[name].file_size == entry["bytes"], f"Size mismatch: {name}")
            with archive.open(name) as stream:
                require(file_digest(stream, "sha256").hexdigest() == entry["sha256"],
                        f"SHA-256 mismatch: {name}")
        for mirror in RESULTS.rglob("*"):
            if mirror.is_file():
                relative = mirror.relative_to(RESULTS).as_posix()
                require(relative in entries, f"Repository file absent from archive: {relative}")
                with mirror.open("rb") as stream:
                    require(file_digest(stream, "sha256").hexdigest() == entries[relative]["sha256"],
                            f"Repository mirror differs from archive: {relative}")
    print(f"Verified {len(entries)} archived files and all committed result mirrors.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, help="Verify the full results ZIP against its internal manifest.")
    args = parser.parse_args()
    check_notebooks()
    check_watchlists()
    if args.archive is not None:
        check_archive(args.archive)


if __name__ == "__main__":
    main()
