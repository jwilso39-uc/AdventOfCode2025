import os
from dotenv import load_dotenv
import requests

load_dotenv()
SESSION_COOKIE = os.environ["AOC_SESSION"]
response = requests.get("https://adventofcode.com/2026/day/2/input", cookies = {'session': SESSION_COOKIE})

if response.status_code == 200:
    input = response.text
else:
    print(f"Error: {response.status_code}")

data = input.strip()

key = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
rev_key = {v: k for k, v in key.items()}

pos = 0
for char in data:
    waypoint = pos % 6
    next_waypoint = key[char]
    if waypoint >= next_waypoint:
        pos += 6 - (waypoint - next_waypoint)
    else:
        pos += next_waypoint - waypoint

print(pos)