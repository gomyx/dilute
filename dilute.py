#!/usr/bin/env python3
"""dilute: millilitres of concentrate for a mix."""
import sys
from math import ceil


def calc(a, b):
    """Arguments: total_ml, ratio_parts."""
    return round(a/(b+1),1)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: dilute.py total_ml ratio_parts")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "ml of concentrate")
