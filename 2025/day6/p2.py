import os
from dotenv import load_dotenv
import requests
import functools
load_dotenv()
SESSION_COOKIE = os.environ["AOC_SESSION"]
response = requests.get("https://adventofcode.com/2025/day/6/input", cookies = {'session': SESSION_COOKIE})

if response.status_code == 200:
    input = response.text
else:
    print(f"Error: {response.status_code}")

input = input.splitlines()

problems = [[]]

args = input[-1].split()
args.reverse()

for i in range(len(input[0])-1,-1,-1):
    value = ""
    for j in range(len(input)-1):
        value += input[j][i]
    if value != ' '*(len(input)-1):
        problems[-1].append(int(value))
    else:
        problems.append([])

total = 0
for i, problem in enumerate(problems):
    if args[i] == "*":
        answer = functools.reduce(lambda a, b: a * b, problem)
    else:
        answer = functools.reduce(lambda a, b: a + b, problem)
    total += answer

print(total)