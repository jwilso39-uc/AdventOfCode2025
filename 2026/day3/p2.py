import requests

SESSION_COOKIE = "53616c7465645f5f975dfa234426bed5d8dd02ba7a5cd909e16555bfa47f61a27b48d14140ae9b10aa31fda034fb5bf2da347cffbd1b0ae010a066d9fe375cfc"
response = requests.get("https://adventofcode.com/2026/day/3/input", cookies = {'session': SESSION_COOKIE})

if response.status_code == 200:
    input = response.text
else:
    print(f"Error: {response.status_code}")

data = input.splitlines()

squares = 0


#get a point
for i in range(len(data)-1):
    for j in range(len(data[0]) - 1):
        if data[i][j] == "#":
            #get an edge
            for ii in range(i, len(data)):
                for jj in range(j+1, len(data[0])):
                    #print(f"[{i}][{j}], [{ii}][{jj}]")
                    if (not (ii==i and jj==j)) and data[ii][jj] == "#":
                        i_diff = ii - i
                        j_diff = jj - j
                        #get other two points
                        iii = ii + j_diff
                        jjj = jj - i_diff
                        iv = iii - i_diff
                        jv = jjj - j_diff
                        #check to make sure points are on the square and hashes
                        if iii < len(data) and jjj >= 0 and iv >= 0 and jv >= 0 and data[iii][jjj] == "#" and data[iv][jv] == "#":
                            print(f"[{i}][{j}], [{ii}][{jj}], [{iii}][{jjj}], [{iv}][{jv}]")
                            squares += 1


print(squares)

