import requests

SESSION_COOKIE = "53616c7465645f5f975dfa234426bed5d8dd02ba7a5cd909e16555bfa47f61a27b48d14140ae9b10aa31fda034fb5bf2da347cffbd1b0ae010a066d9fe375cfc"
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