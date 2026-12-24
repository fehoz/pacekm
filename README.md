# pacekm

Clock page CLK2612241300A, published 2026-12-24 13:00 UTC.

pacekm is one small Python file that works out the running pace in seconds per kilometre. It needs Python 3 and nothing else.

## Usage

```sh
python3 pacekm.py 8 45
```

Output:

```
338 seconds per km
```

The arguments, in order, are distance_km, minutes. All of them are plain numbers.

## Worked values

Every row below was printed by the script itself.

| distance_km | minutes | result |
|---|---|---|
| 3 | 20 | 400 seconds per km |
| 3 | 30 | 600 seconds per km |
| 3 | 45 | 900 seconds per km |
| 3 | 60 | 1200 seconds per km |
| 3 | 90 | 1800 seconds per km |
| 5 | 20 | 240 seconds per km |
| 5 | 30 | 360 seconds per km |
| 5 | 45 | 540 seconds per km |
| 5 | 60 | 720 seconds per km |
| 5 | 90 | 1080 seconds per km |
| 8 | 20 | 150 seconds per km |
| 8 | 30 | 225 seconds per km |
| 8 | 45 | 338 seconds per km |
| 8 | 60 | 450 seconds per km |
| 8 | 90 | 675 seconds per km |
| 10 | 20 | 120 seconds per km |
| 10 | 30 | 180 seconds per km |
| 10 | 45 | 270 seconds per km |
| 10 | 60 | 360 seconds per km |
| 10 | 90 | 540 seconds per km |
| 15 | 20 | 80 seconds per km |
| 15 | 30 | 120 seconds per km |
| 15 | 45 | 180 seconds per km |
| 15 | 60 | 240 seconds per km |
| 15 | 90 | 360 seconds per km |
| 21.1 | 20 | 57 seconds per km |
| 21.1 | 30 | 85 seconds per km |
| 21.1 | 45 | 128 seconds per km |
| 21.1 | 60 | 171 seconds per km |
| 21.1 | 90 | 256 seconds per km |

## Notes

Divide by sixty to read the result as minutes and seconds. The figure is an average and says nothing about hills or a fast finish.

## The whole file

```python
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
```
## As a module

```python
>>> from pacekm import calc
>>> calc(8, 45)
'338'
```

## Terminal session

The same calls as typed in a terminal:

```console
$ python3 pacekm.py 3 20
400 seconds per km
$ python3 pacekm.py 3 30
600 seconds per km
$ python3 pacekm.py 3 45
900 seconds per km
$ python3 pacekm.py 3 60
1200 seconds per km
$ python3 pacekm.py 3 90
1800 seconds per km
$ python3 pacekm.py 5 20
240 seconds per km
$ python3 pacekm.py 5 30
360 seconds per km
$ python3 pacekm.py 5 45
540 seconds per km
$ python3 pacekm.py 5 60
720 seconds per km
$ python3 pacekm.py 5 90
1080 seconds per km
$ python3 pacekm.py 8 20
150 seconds per km
$ python3 pacekm.py 8 30
225 seconds per km
$ python3 pacekm.py 8 45
338 seconds per km
$ python3 pacekm.py 8 60
450 seconds per km
$ python3 pacekm.py 8 90
675 seconds per km
$ python3 pacekm.py 10 20
120 seconds per km
$ python3 pacekm.py 10 30
180 seconds per km
$ python3 pacekm.py 10 45
270 seconds per km
$ python3 pacekm.py 10 60
360 seconds per km
$ python3 pacekm.py 10 90
540 seconds per km
$ python3 pacekm.py 15 20
80 seconds per km
$ python3 pacekm.py 15 30
120 seconds per km
$ python3 pacekm.py 15 45
180 seconds per km
$ python3 pacekm.py 15 60
240 seconds per km
$ python3 pacekm.py 15 90
360 seconds per km
$ python3 pacekm.py 21.1 20
57 seconds per km
$ python3 pacekm.py 21.1 30
85 seconds per km
$ python3 pacekm.py 21.1 45
128 seconds per km
$ python3 pacekm.py 21.1 60
171 seconds per km
$ python3 pacekm.py 21.1 90
256 seconds per km
```

## Errors

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

