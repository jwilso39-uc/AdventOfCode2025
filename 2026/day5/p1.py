import os
from enum import Enum
from itertools import product

import requests
from dotenv import load_dotenv

load_dotenv()
SESSION_COOKIE = os.environ["AOC_SESSION"]
response = requests.get("https://adventofcode.com/2026/day/5/input", cookies = {'session': SESSION_COOKIE})

if response.status_code == 200:
    input = response.text
else:
    print(f"Error: {response.status_code}")

#define operations
class Operation(Enum):
    APPEND = 1
    MULTIPLY = 2
    DIVIDE = 3
    REPLACE = 4
    OCTAL = 5
    DELETE = 6

#define function to get operation
def get_op(op: Operation, A: int = 0, B: int = 0):
    match op:
        case Operation.APPEND:
            def append(num: int):
                if num == 0:
                    return A
                return int(str(num) + str(A))
            return append
        case Operation.MULTIPLY:
            def multiply(num: int):
                return num * A
            return multiply
        case Operation.DIVIDE:
            def divide(num: int):
                return num // A
            return divide
        case Operation.REPLACE:
            def replace(num: int):
                return int(str(num).replace(str(A), str(B)))
            return replace
        case Operation.OCTAL:
            def octal(num: int):
                if num == 0:
                    return 0
                num = abs(num)
                digits = []
                while num > 0:
                    digits.append(str(num % 8))
                    num //= 8
                return int("".join(reversed(digits)))
            return octal
        case Operation.DELETE:
            def delete(num: int):
                if num < 10:
                    return 0
                return int(str(num)[:-1])
            return delete

ops = input.split("[")[1:]

#get list of functions
funcs = []
for op in ops:
    A = 0
    B = 0
    if op[0] == "*":
        func = Operation.MULTIPLY
        A = int(op[1:].rstrip("] "))
    elif op[0] == "/":
        func = Operation.DIVIDE
        A = int(op[1:].rstrip("] "))
    elif op[0] == "o":
        func = Operation.OCTAL
    elif op[0] == "b":
        func = Operation.DELETE
    elif "->" in op:
        func = Operation.REPLACE
        A, B = [int(x) for x in op.rstrip("] ").split("->")]
    else:
        func = Operation.APPEND
        A = int(op.rstrip("] "))

    funcs.append(get_op(func, A, B))

#iterate through all options to get numbers that you can get to
sols = set()
sols.add(0)

#i'm dumb so just doing 1 then 2 then 3
#"readability" i.e. doing things stupidly

for seq in product(funcs, repeat=1):
    num = 0
    num1 = seq[0](num)
    sols.add(num1)

for seq in product(funcs, repeat=2):
    num = 0
    num1 = seq[0](num)
    num2 = seq[1](num1)
    sols.add(num2)

for seq in product(funcs, repeat=3):
    num = 0
    num1 = seq[0](num)
    num2 = seq[1](num1)
    num3 = seq[2](num2)
    sols.add(num3)


print(sols)
print(sum(sols))
