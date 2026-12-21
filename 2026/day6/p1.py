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

#mark nodes on edges
infected = []
for node, edges in graph.items():
    if len(edges) < 4:
        infected.append(node)

#iteratively infect connected nodes
while True:
    infected_new = []
    for node, edges in graph.items():
        if node in infected:
            continue
        for edge in edges:
            if edge in infected:
                infected_new.append(node)
                found = True
                break
    if not infected_new:
        break
    infected = infected + infected_new

#get last node infected, must be center node
print(infected[-1])