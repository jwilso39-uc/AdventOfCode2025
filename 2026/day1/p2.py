import requests

SESSION_COOKIE = "53616c7465645f5f975dfa234426bed5d8dd02ba7a5cd909e16555bfa47f61a27b48d14140ae9b10aa31fda034fb5bf2da347cffbd1b0ae010a066d9fe375cfc"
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