import os
from dotenv import load_dotenv
import requests
load_dotenv()
SESSION_COOKIE = os.environ["AOC_SESSION"]
response = requests.get("https://adventofcode.com/2025/day/1/input", cookies = {'session': SESSION_COOKIE})

if response.status_code == 200:
    input = response.text
else:
    print(f"Error: {response.status_code}")

data = input.splitlines()

dial = 50
password = 0
for turn in data:
    direction = turn[0]
    clicks = int(turn[1:])
    if direction == 'R':
        dial = (dial + clicks) % 100
    else:
        dial = (dial - clicks) % 100
    if dial == 0:
        password += 1

print(f"The true password is: {password}")