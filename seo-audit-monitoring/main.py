"""Track imported SEO audit snapshots; does not crawl websites."""
import argparse
import csv
import json
import math
from datetime import date
from urllib.parse import urlsplit

METRICS = ("health_score", "broken_links", "missing_titles", "missing_descriptions", "lcp_ms")

def load_audits(path):
    snapshots = {}
    with open(path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            url = urlsplit(row["website"])
            if url.scheme not in ("http", "https") or not url.hostname:
                raise ValueError("Invalid website URL")
            day = date.fromisoformat(row["date"])
            values = {key: float(row[key]) for key in METRICS}
            if any(not math.isfinite(v) or v < 0 for v in values.values()) or values["health_score"] > 100:
                raise ValueError("Invalid metric")
            for key in ("broken_links", "missing_titles", "missing_descriptions"):
                if not values[key].is_integer():
                    raise ValueError("Issue counts must be integers")
            site = row["website"].rstrip("/")
            if day in snapshots.setdefault(site, {}):
                raise ValueError("Duplicate website/date")
            snapshots[site][day] = values
    return snapshots

def summarize(snapshots):
    report = {}
    for site, audits in sorted(snapshots.items()):
        days = sorted(audits)
        latest = audits[days[-1]]
        previous = audits[days[-2]] if len(days) > 1 else None
        changes = {k: round(latest[k] - previous[k], 4) for k in METRICS} if previous is not None else None
        regressions = [k for k in METRICS if changes is not None and
                       (changes[k] < 0 if k == "health_score" else changes[k] > 0)]
        report[site] = {"latest_date": days[-1].isoformat(), "latest": latest,
                        "changes": changes, "regressions": regressions,
                        "history": [{"date": d.isoformat(), **audits[d]} for d in days]}
    return report

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    print(json.dumps(summarize(load_audits(args.csv_file)), indent=2))

if __name__ == "__main__":
    main()
