import requests

SESSION_COOKIE = "53616c7465645f5f975dfa234426bed5d8dd02ba7a5cd909e16555bfa47f61a27b48d14140ae9b10aa31fda034fb5bf2da347cffbd1b0ae010a066d9fe375cfc"
response = requests.get("https://adventofcode.com/2026/day/4/input", cookies = {'session': SESSION_COOKIE})

if response.status_code == 200:
    input = response.text
else:
    print(f"Error: {response.status_code}")

data = input.replace('\n', '')
print(data)

key = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
revkey = {v: k for k, v in key.items()}

instructions = 0

for line in data:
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