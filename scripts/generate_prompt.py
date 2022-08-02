"""Light prompt generator for NightlySpark."""
import random
from typing import List

PROMPTS: List[str] = [
    "What tiny progress surprised you today?",
    "Which micro-habit deserves a quick thank you note?",
    "What tool kept you calm when things got noisy?",
    "Name a signal that reminded you you are moving forward.",
]


def pick_prompt() -> str:
    return random.choice(PROMPTS)


def main() -> None:
    print(pick_prompt())


if __name__ == "__main__":
    main()
