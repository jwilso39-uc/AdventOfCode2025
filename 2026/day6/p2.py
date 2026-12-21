import os
from collections import defaultdict

import requests
from dotenv import load_dotenv

load_dotenv()
SESSION_COOKIE = os.environ["AOC_SESSION"]
response = requests.get("https://adventofcode.com/2026/day/6/input", cookies = {'session': SESSION_COOKIE})

if response.status_code == 200:
    input = response.text
else:
    print(f"Error: {response.status_code}")

#parse input
data = input.splitlines()
graph = defaultdict(list)
for line in data:
    node, edges_str = line.split("-")
    edges = edges_str.split(",")
    for edge in edges:
        graph[node].append(edge)
        graph[edge].append(node)

#layout on grid
#try four times once with each corner in top left
target1 = (47,30)
target2 = (29,59)
target3 = (56,35)

#get four corners
corners = []
for node, edges in graph.items():
    if len(edges) == 2:
        corners.append(node)

for corner in corners:
    #pick one flip or the other
    for flip in [0, 1]:
        grid = [[0 for _ in range(41)] for _ in range(41)]
        grid[0][0] = corner
        grid[0][1] = graph[corner][flip]
        prev = []
        for i in range(41):
            for j in range(41):
                if grid[i][j] != 0:
                    prev.append(grid[i][j])
                    continue
                #get options
                if j != 0:
                    options = graph[prev[-1]]
                else:
                    options = graph[grid[i-1][j]]
                for option in options:
                    #don't use option already linked up
                    if option in prev:
                        continue
                    #pick option either linking up with corner or at edge
                    if i == 0 and len(graph[option]) <= 3:
                        next_val = option
                        break
                    if i > 0 and grid[i-1][j] in graph[option]:
                        next_val = option
                        break
                grid[i][j] = next_val
                prev.append(next_val)
        #print grid
        target = '1'
        first_match = next(((r, c) for r, row in enumerate(grid) for c, val in enumerate(row) if val == target),None)
        diff1 = target1[0] - first_match[0], target1[1] - first_match[1]
        #print(f"x1 = {first_match}, target = {target1}, diff = {diff1}")
        target = '2'
        first_match = next(((r, c) for r, row in enumerate(grid) for c, val in enumerate(row) if val == target),None)
        diff2 = first_match[0] + diff1[0], first_match[1] + diff1[1]
        print(f"x2 = {first_match}, target = {target2}, achieved = {diff2}")
        if diff2 == target2:
            target = '3'
            first_match = next(((r, c) for r, row in enumerate(grid) for c, val in enumerate(row) if val == target),None)
            diff3 = first_match[0] + diff1[0], first_match[1] + diff1[1]
            if diff3 == target3:
                #find 2026
                target = '2026'
                first_match = next(((r, c) for r, row in enumerate(grid) for c, val in enumerate(row) if val == target),None)
                diff2026 = first_match[0] + diff1[0], first_match[1] + diff1[1]
                print(diff2026)

        