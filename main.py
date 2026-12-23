#!/usr/bin/env python3
"""The fridge states its evidence; the line lands in /output/entry.txt."""
import pathlib

EXCUSE = 'I have the 1:58 timestamp, your fingerprints, and deep shame.'


def main() -> None:
    target = pathlib.Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
