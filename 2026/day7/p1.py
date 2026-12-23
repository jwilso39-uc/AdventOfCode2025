from __future__ import annotations
import os
from collections import defaultdict
from enum import Enum


import requests
from dotenv import load_dotenv

load_dotenv()
SESSION_COOKIE = os.environ["AOC_SESSION"]
response = requests.get("https://adventofcode.com/2026/day/7/input", cookies = {'session': SESSION_COOKIE})

if response.status_code == 200:
    input = response.text
else:
    print(f"Error: {response.status_code}")

data = input.splitlines()

class InstructionType(Enum):
    LOCATION = 1
    REFERENCE = 2
    BETWEEN = 3

things = {}
for line in data:
    item, inst = line.split(" is ")
    if "at " in inst:
        type = InstructionType.LOCATION
        inst = inst.removeprefix("at ")
        loc = tuple(map(int, inst.split(",")))
        things[item] = [type, loc]
    elif "between " in inst:
        type = InstructionType.BETWEEN
        things[item] = [type, inst.removeprefix("between ").split(" and ")]
    else:
        type = InstructionType.REFERENCE
        offset, thing = inst.split(" from ")
        offset = tuple(map(int, offset.split(",")))
        things[item] = [type, offset, thing]

things_real = {}

class Thing:
    def __init__(self, type: InstructionType, A: str | None = None, B: str | None = None, coords: tuple | None = None) -> None:
        if A == "PJND":
            print("here")
        if A and not things_real.get(A):
            match things[A][0]:
                case InstructionType.LOCATION:
                    things_real[A] = Thing(InstructionType.LOCATION, coords = things[A][1])
                case InstructionType.REFERENCE:
                    things_real[A] = Thing(InstructionType.REFERENCE, A = things[A][2], coords = things[A][1])
                case InstructionType.BETWEEN:
                    things_real[A] = Thing(InstructionType.BETWEEN, A = things[A][1][0], B = things[A][1][1])
        if B and not things_real.get(B):
            match things[B][0]:
                case InstructionType.LOCATION:
                    things_real[B] = Thing(InstructionType.LOCATION, coords = things[B][1])
                case InstructionType.REFERENCE:
                    things_real[B] = Thing(InstructionType.REFERENCE, A = things[B][2], coords = things[B][1])
                case InstructionType.BETWEEN:
                    things_real[B] = Thing(InstructionType.BETWEEN, A = things[B][1][0], B = things[B][1][1])
        self.type = type
        if self.type == InstructionType.LOCATION:
            self.loc = coords
        elif self.type == InstructionType.REFERENCE:
            self.loc = (things_real[A].loc[0] + coords[0], things_real[A].loc[1] + coords[1]) # type: ignore
        else:
            self.loc = ((things_real[A].loc[0] + things_real[B].loc[0]) // 2, (things_real[A].loc[1] + things_real[B].loc[1]) // 2)

shovel = Thing(InstructionType.BETWEEN, A = things["SHOVEL"][1][0], B = things["SHOVEL"][1][1])
print(shovel.loc)
