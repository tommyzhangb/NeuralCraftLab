"""Small CLI to interact with NightlySpark."""
import argparse
from datetime import datetime
from typing import List

from nightlyspark.diary import Entry, Mood


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="NightlySpark quick logging CLI")
    parser.add_argument("--spark", nargs="*", help="Short spark notes")
    parser.add_argument("--mood", default="calm", help="Mood label for the log")
    parser.add_argument("--intensity", type=int, default=6, help="Mood intensity 1-10")
    return parser.parse_args()


def snapshot(args: argparse.Namespace) -> Entry:
    now = datetime.now()
    highlights = args.spark or []
    mood = Mood(label=args.mood, intensity=args.intensity)
    return Entry(timestamp=now, mood=mood, highlights=highlights)


def main() -> None:
    args = parse_args()
    entry = snapshot(args)
    print(entry.summarize())


if __name__ == "__main__":
    main()
