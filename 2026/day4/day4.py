import numpy as np

with open('input.txt', 'r') as file:
    a = [line.strip() for line in file]

lines = []
for i in range(len(a)):
    lines.append(list(a[i]))

part2 = [[]]
for i in range(len(a)):
    part2[0] = part2[0] + list(a[i])


print(len(part2[0]))
lines = part2
answer = 0

for i in range(len(lines)):
    for ii in range(1, len(lines[i]) + 1):
        res = [lines[i][iii:iii + ii] for iii in range(0, len(lines[i]), ii)]
        if(len(res[len(res) - 1]) != ii):
            for iii in range (ii - len(res[len(res) - 1])):
                res[len(res) - 1].append('?')


        collide = np.full(ii, '?')
        broken = 0
        for iii in range(len(res)): # check collision
            for iv in range(len(res[0])):
                if(collide[iv] == '?'):
                    collide[iv] = res[iii][iv]
                elif(res[iii][iv] == '?'):
                    a
                elif(collide[iv] != res[iii][iv]):
                    broken = 1
                    break
            if(broken):
                break
        if(not broken):
            answer = answer + ii
            break

print(answer)