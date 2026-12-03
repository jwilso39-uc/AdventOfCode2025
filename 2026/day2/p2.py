import requests

SESSION_COOKIE = "53616c7465645f5f975dfa234426bed5d8dd02ba7a5cd909e16555bfa47f61a27b48d14140ae9b10aa31fda034fb5bf2da347cffbd1b0ae010a066d9fe375cfc"
response = requests.get("https://adventofcode.com/2026/day/2/input", cookies = {'session': SESSION_COOKIE})

if response.status_code == 200:
    input = response.text
else:
    print(f"Error: {response.status_code}")

data = input.strip()

key = set(data)

#this is really simple if all colors are present
#even without it's just based on the number of colors and the math
#but of course they threw a wrench in the real one where you need to know how far each change is
changes = len(key) - 1

#real one has no g, so one is just 4
dist = (len(data) - changes) * 6 + ((changes-1)* 5) + 4
print(dist)