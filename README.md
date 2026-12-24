# dilute

Clock page CLK2612241630A, published 2026-12-24 16:30 UTC.

dilute is one small Python file that works out the millilitres of concentrate for a mix. It needs Python 3 and nothing else.

## About the numbers

A ratio of one to four means one part concentrate and four parts water. Always follow the safety sheet of the product you are mixing.

## Terminal session

The same calls as typed in a terminal:

```console
$ python3 dilute.py 250 1
125.0 ml of concentrate
$ python3 dilute.py 250 4
50.0 ml of concentrate
$ python3 dilute.py 250 10
22.7 ml of concentrate
$ python3 dilute.py 250 50
4.9 ml of concentrate
$ python3 dilute.py 250 100
2.5 ml of concentrate
$ python3 dilute.py 500 1
250.0 ml of concentrate
$ python3 dilute.py 500 4
100.0 ml of concentrate
$ python3 dilute.py 500 10
45.5 ml of concentrate
$ python3 dilute.py 500 50
9.8 ml of concentrate
$ python3 dilute.py 500 100
5.0 ml of concentrate
$ python3 dilute.py 750 1
375.0 ml of concentrate
$ python3 dilute.py 750 4
150.0 ml of concentrate
$ python3 dilute.py 750 10
68.2 ml of concentrate
$ python3 dilute.py 750 50
14.7 ml of concentrate
$ python3 dilute.py 750 100
7.4 ml of concentrate
$ python3 dilute.py 1000 1
500.0 ml of concentrate
$ python3 dilute.py 1000 4
200.0 ml of concentrate
$ python3 dilute.py 1000 10
90.9 ml of concentrate
$ python3 dilute.py 1000 50
19.6 ml of concentrate
$ python3 dilute.py 1000 100
9.9 ml of concentrate
$ python3 dilute.py 5000 1
2500.0 ml of concentrate
$ python3 dilute.py 5000 4
1000.0 ml of concentrate
$ python3 dilute.py 5000 10
454.5 ml of concentrate
$ python3 dilute.py 5000 50
98.0 ml of concentrate
$ python3 dilute.py 5000 100
49.5 ml of concentrate
$ python3 dilute.py 10000 1
5000.0 ml of concentrate
$ python3 dilute.py 10000 4
2000.0 ml of concentrate
$ python3 dilute.py 10000 10
909.1 ml of concentrate
$ python3 dilute.py 10000 50
196.1 ml of concentrate
$ python3 dilute.py 10000 100
99.0 ml of concentrate
```

## Run it

```sh
python3 dilute.py 750 10
```

Output:

```
68.2 ml of concentrate
```

The arguments, in order, are total_ml, ratio_parts. All of them are plain numbers.

## Examples

Every row below was printed by the script itself.

| total_ml | ratio_parts | result |
|---|---|---|
| 250 | 1 | 125.0 ml of concentrate |
| 250 | 4 | 50.0 ml of concentrate |
| 250 | 10 | 22.7 ml of concentrate |
| 250 | 50 | 4.9 ml of concentrate |
| 250 | 100 | 2.5 ml of concentrate |
| 500 | 1 | 250.0 ml of concentrate |
| 500 | 4 | 100.0 ml of concentrate |
| 500 | 10 | 45.5 ml of concentrate |
| 500 | 50 | 9.8 ml of concentrate |
| 500 | 100 | 5.0 ml of concentrate |
| 750 | 1 | 375.0 ml of concentrate |
| 750 | 4 | 150.0 ml of concentrate |
| 750 | 10 | 68.2 ml of concentrate |
| 750 | 50 | 14.7 ml of concentrate |
| 750 | 100 | 7.4 ml of concentrate |
| 1000 | 1 | 500.0 ml of concentrate |
| 1000 | 4 | 200.0 ml of concentrate |
| 1000 | 10 | 90.9 ml of concentrate |
| 1000 | 50 | 19.6 ml of concentrate |
| 1000 | 100 | 9.9 ml of concentrate |
| 5000 | 1 | 2500.0 ml of concentrate |
| 5000 | 4 | 1000.0 ml of concentrate |
| 5000 | 10 | 454.5 ml of concentrate |
| 5000 | 50 | 98.0 ml of concentrate |
| 5000 | 100 | 49.5 ml of concentrate |
| 10000 | 1 | 5000.0 ml of concentrate |
| 10000 | 4 | 2000.0 ml of concentrate |
| 10000 | 10 | 909.1 ml of concentrate |
| 10000 | 50 | 196.1 ml of concentrate |
| 10000 | 100 | 99.0 ml of concentrate |

## Source

```python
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
```
## What it does not do

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## From Python

```python
>>> from dilute import calc
>>> calc(750, 10)
'68.2'
```

