"""Robust rolling energy anomaly detection using past observations only."""
import argparse
import csv
import math
from collections import deque
from statistics import median


def detect(values, window=12, threshold=3.5, noise_floor=0.1):
    if window < 3 or threshold <= 0 or noise_floor <= 0:
        raise ValueError("Invalid detection parameters")
    history = deque(maxlen=window)
    for value in values:
        if not math.isfinite(value) or value < 0:
            raise ValueError("Energy readings must be finite and nonnegative")
        score = None
        if len(history) == window:
            center = median(history)
            mad = median(abs(x - center) for x in history)
            score = (value - center) / max(1.4826 * mad, noise_floor)
        yield score, score is not None and abs(score) >= threshold
        history.append(value)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input")
    parser.add_argument("--window", type=int, default=12)
    args = parser.parse_args()
    with open(args.input, newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    writer = csv.writer(__import__("sys").stdout)
    writer.writerow(["timestamp", "kwh", "robust_score", "anomaly"])
    for row, (score, flag) in zip(rows, detect((float(r["kwh"]) for r in rows), args.window)):
        writer.writerow([row["timestamp"], row["kwh"], "" if score is None else round(score, 3), flag])


if __name__ == "__main__":
    main()
