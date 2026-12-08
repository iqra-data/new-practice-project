"""Aggregate November 2026 synthetic channel performance."""
import csv
import json
from collections import defaultdict
from datetime import date
from decimal import Decimal
from pathlib import Path

def analyze(path):
    totals = defaultdict(lambda: [0, 0, Decimal("0"), 0, 0])
    seen = set()
    with open(path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            day = date.fromisoformat(row["date"])
            channel = row["channel"].strip()
            key = (day, channel)
            if day.year != 2026 or day.month != 11 or not channel or key in seen:
                raise ValueError("Invalid or duplicate November record")
            seen.add(key)
            sessions, orders, clicks, impressions = (int(row[k]) for k in ("sessions", "orders", "search_clicks", "search_impressions"))
            revenue = Decimal(row["revenue_eur"])
            if not revenue.is_finite() or revenue < 0 or min(sessions, orders, clicks, impressions) < 0 or orders > sessions or clicks > impressions:
                raise ValueError("Invalid metrics")
            for i, value in enumerate((sessions, orders, revenue, clicks, impressions)):
                totals[channel][i] += value
    def metrics(values):
        sessions, orders, revenue, clicks, impressions = values
        return {"sessions": sessions, "orders": orders, "revenue_eur": str(revenue.quantize(Decimal("0.01"))),
                "conversion_pct": round(100 * orders / sessions, 2) if sessions else None,
                "search_ctr_pct": round(100 * clicks / impressions, 2) if impressions else None}
    overall = [sum(v[i] for v in totals.values()) for i in range(5)]
    overall[2] = Decimal(overall[2])
    return {"period": "2026-11", "overall": metrics(overall), "channels": {k: metrics(v) for k,v in sorted(totals.items())}}

if __name__ == "__main__":
    print(json.dumps(analyze(Path(__file__).with_name("sample.csv")), indent=2))
