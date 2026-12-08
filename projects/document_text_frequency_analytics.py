"""Simple text statistics with no third-party dependencies."""
import argparse
import re
from collections import Counter
from pathlib import Path


def analyze(text: str) -> dict:
    words = re.findall(r"\b[\w']+\b", text.lower(), flags=re.UNICODE)
    return {
        "characters": len(text),
        "lines": len(text.splitlines()),
        "words": len(words),
        "unique_words": len(set(words)),
        "top_words": Counter(words).most_common(5),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze a UTF-8 text file")
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    for key, value in analyze(args.file.read_text(encoding="utf-8")).items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
