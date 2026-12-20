import os
from enum import Enum
from time import sleep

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


#go through all trees of solutions, prune when you're at a value you've already been to
sols = set()
sols.add(0)
starts = set()
starts.add(0)
while True:
    next = set()
    for start in starts:
        for func in funcs:
            #walrus operator!!!
            if (num := func(start)) not in sols and num < 10000:
                next.add(num)
                sols.add(num)

    #can't get to any new values
    if not next:
        break

    #i think it's ok to not copy here
    print(f"From {starts}, was able to get to {next}")
    starts = next

    sleep(1)
    
print(sum(sols))


    

