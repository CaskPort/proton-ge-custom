#!/usr/bin/env python3
"""Reserve at least 20 minutes of the six-hour runner for cleanup/artifacts."""
import sys

def budget(start, now):
    elapsed = now - start
    if elapsed < 0:
        raise ValueError("clock moved backwards")
    seconds = min(320 * 60, 340 * 60 - elapsed)
    if seconds <= 0:
        raise ValueError("no Make budget remains")
    return seconds

if __name__ == "__main__":
    print(budget(int(sys.argv[1]), int(sys.argv[2])))
