import os
from dotenv import load_dotenv
import requests

load_dotenv()
SESSION_COOKIE = os.environ["AOC_SESSION"]
response = requests.get("https://adventofcode.com/2026/day/3/input", cookies = {'session': SESSION_COOKIE})

if response.status_code == 200:
    input = response.text
else:
    print(f"Error: {response.status_code}")

data = input.splitlines()

squares = 0

for i in range(len(data)-1):
    for j in range(len(data[0]) - 1):
        if data[i][j] == "#":
            #find bottom left of square
            for ii in range(i+1, len(data)):
                if data[ii][j] == "#":
                    #other two corners are determined
                    square_len = ii - i
                    jj = j + square_len
                    if jj < len(data[0]) and data[i][jj] == "#" and data[ii][jj] == "#":
                        squares += 1

print(squares)

