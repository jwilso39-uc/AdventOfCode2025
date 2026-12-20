import os
from dotenv import load_dotenv
import requests

load_dotenv()
SESSION_COOKIE = os.environ["AOC_SESSION"]
response = requests.get("https://adventofcode.com/2026/day/1/input", cookies = {'session': SESSION_COOKIE})

if response.status_code == 200:
    input = response.text
else:
    print(f"Error: {response.status_code}")

data = input.splitlines()

hist = {}

for id in data:
    hist[id] = hist.get(id, 0) + 1

max_val = len(data)
top_vals = [(0, max_val), (0, max_val), (0, max_val)]
for k, v in hist.items():
    if v < top_vals[0][1]:
        top_vals = top_vals[1:] + [(int(k), v)]
        top_vals.sort(key= lambda x: x[1], reverse=True)

print(top_vals[0][0]*top_vals[1][0]*top_vals[2][0])