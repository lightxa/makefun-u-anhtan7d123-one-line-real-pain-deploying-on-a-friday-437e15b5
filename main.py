#!/usr/bin/env python3
"""One-line Friday deploy entry: staging lied, prod paged, exorcist required."""
import os
import sys

LINE = (
    "Staging called my Friday deploy 'just a flag flip'; "
    "prod paged me Saturday because checkout now needed "
    "a rollback and an exorcist."
)
FALLBACK = "I deployed on Friday and prod paged me Saturday for the rollback."


def validate(text):
    """Return text if it passes the 1-140 char single-line gate, else fallback."""
    if not isinstance(text, str):
        return FALLBACK
    cleaned = " ".join(text.split())
    if not cleaned or len(cleaned) > 140:
        return FALLBACK
    return cleaned


def output_path():
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main():
    text = validate(LINE)
    path = output_path()
    try:
        parent = os.path.dirname(os.path.abspath(path))
        os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        # Fallback: write beside the script so a run never produces nothing.
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(local, "w", encoding="utf-8") as fh:
            fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
