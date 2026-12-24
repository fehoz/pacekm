#!/usr/bin/env python3
"""pacekm: running pace in seconds per kilometre."""
import sys
from math import ceil


def calc(a, b):
    """Arguments: distance_km, minutes."""
    return round(b*60/a)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: pacekm.py distance_km minutes")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "seconds per km")
