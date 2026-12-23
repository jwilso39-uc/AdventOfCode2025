from __future__ import annotations

import os

import requests
import sympy as sp
from dotenv import load_dotenv

load_dotenv()
SESSION_COOKIE = os.environ["AOC_SESSION"]
response = requests.get("https://adventofcode.com/2026/day/7/input", cookies = {'session': SESSION_COOKIE})

if response.status_code == 200:
    input = response.text
else:
    print(f"Error: {response.status_code}")

data = input.splitlines()

eqs_x = []
eqs_y = []
symbols = set()
for line in data:
    item, inst = line.split(" is ")
    if "at " in inst:
        item = sp.symbols(item)
        symbols.add(item)
        x, y = map(int, inst.removeprefix("at ").split(","))
        eqs_x.append(sp.Eq(item, x))
        eqs_y.append(sp.Eq(item, y))
    elif "between " in inst:
        item = sp.symbols(item)
        symbols.add(item)
        a, b = inst.removeprefix("between ").split(" and ")
        a = sp.symbols(a)
        b = sp.symbols(b)
        symbols.add(a)
        symbols.add(b)
        eqs_x.append(sp.Eq((a + b) / 2, item))
        eqs_y.append(sp.Eq((a + b) / 2, item))
    else:
        offset, thing = inst.split(" from ")
        x, y = tuple(map(int, offset.split(",")))
        item = sp.symbols(item)
        thing = sp.symbols(thing)
        symbols.add(item)
        symbols.add(thing)
        eqs_x.append(sp.Eq(thing + x, item))
        eqs_y.append(sp.Eq(thing + y, item))

x_val = sp.solve(eqs_x, symbols)
y_val = sp.solve(eqs_y, symbols)
target=sp.symbols("X")
print(f"{x_val[target]},{y_val[target]}")