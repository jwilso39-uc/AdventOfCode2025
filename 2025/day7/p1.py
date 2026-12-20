import os
from dotenv import load_dotenv
import requests
load_dotenv()
SESSION_COOKIE = os.environ["AOC_SESSION"]
response = requests.get("https://adventofcode.com/2025/day/7/input", cookies = {'session': SESSION_COOKIE})

if response.status_code == 200:
    input = response.text
else:
    print(f"Error: {response.status_code}")

input = input.splitlines()


beams = set()
beams.add(input[0].find('S'))

splits = 0

for line in input[1:]:
    next_line_beams = beams.copy()
    for beam in beams:
        if line[beam] == '^':
            next_line_beams.remove(beam)
            next_line_beams.add(beam+1)
            next_line_beams.add(beam-1)
            splits+=1
    beams = next_line_beams.copy()

print(splits)

