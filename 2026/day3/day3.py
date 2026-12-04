with open('input.txt', 'r') as file:
    a = [line.strip() for line in file]

grid = []
for i in range(len(a)):
    grid.append(list(a[i]))

answer = 0

for i in range(len(grid)):
    for ii in range(len(grid[i])):
        if(grid[i][ii] == '#'):
            for iii in range(ii + 1, len(grid[i])):
                if(grid[i][iii] == '#'):
                    side = iii - ii
                    if(i + side < len(grid)):
                        if(grid[i + side][ii] == '#' and grid[i + side][iii] == '#'):
                            answer = answer + 1

answer2 = 0

def check(a, grid):
    return a[0] >= 0 and a[0] < len(grid) and a[1] >= 0 and a[1] < len(grid[0]) and grid[a[0]][a[1]] == '#'

for i in range(len(grid)):
    for ii in range(len(grid[i])):
        if(grid[i][ii] == '#'):
            for iii in range(i, len(grid)):
                for iv in range(ii + 1, len(grid[i])):
                    if(grid[iii][iv] == '#'):
                        sideyx = [iii - i, iv - ii]
                        thirdcorner = [i + sideyx[1], ii - sideyx[0]]
                        fourthcorner = [iii + sideyx[1], iv - sideyx[0]]
                        if(check(thirdcorner, grid) and check(fourthcorner, grid)):
                            answer2 = answer2 + 1


print(len(grid), len(grid[0]))
print(answer2)