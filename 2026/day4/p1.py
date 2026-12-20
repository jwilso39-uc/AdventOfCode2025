import os
from dotenv import load_dotenv
import requests

load_dotenv()
SESSION_COOKIE = os.environ["AOC_SESSION"]
response = requests.get("https://adventofcode.com/2026/day/4/input", cookies = {'session': SESSION_COOKIE})

if response.status_code == 200:
    input = response.text
else:
    print(f"Error: {response.status_code}")

key = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
revkey = {v: k for k, v in key.items()}

instructions = 0

for line in input:
    #loop through every length of code
    for i in range(1, len(line) + 1):
        found = 0
        #split code into sections
        for j in range(i):
            code_subset = [item for item in line[j::i] if item != "?"]
            if len(set(code_subset)) <= 1:
                #print(f"code: {line}, code_subset: {code_subset}, instructions: {i}")
                found += 1
        if found == i:
            instructions += i
            break

print(instructions)