#!/usr/bin/env python3
"""The Funniest Lazy One-Liner -- make.fun entry.

Writes one joke about being lazy (at most 200 characters) to
/output/entry.txt, where the sealed scorer reads it.
"""

import os

JOKE = "I hired a personal trainer, then outsourced my workouts to him and took a nap to celebrate the delegation."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
