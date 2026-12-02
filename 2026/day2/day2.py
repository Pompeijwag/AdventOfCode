with open('input.txt', 'r') as file:
    a = [line.strip() for line in file]

a = list(a[0])

dic = {"r": 1, "o" : 2, "y": 3, "g": 4, "b": 5, "v": 6}
count = {"r": 0, "o" : 0, "y": 0, "g": 0, "b": 0, "v": 0}
rev = {1: "r", 2 : "o", 3 : "y", 4 : "g", 5 : "b" , 6: "v"}
pos = "r"
answer = 0


for i in range(len(a)):
    count[a[i]] = count[a[i]] + 1

for i in range(len(a)):
    if(dic[a[i]] > dic[pos]):
        answer = answer + (dic[a[i]] - dic[pos])
    else:
        answer = answer + (dic[a[i]] + 6 - dic[pos])
    pos = a[i]

print(answer)

print(count)

pos = "r"
answer2 = 0

while(True):
    if(count[pos] > 0):
        answer2 = answer2 + 6
        count[pos] = count[pos] - 1
    else:
        curposindex = dic[pos]
        i = 1
        while(i < 6):
            newindex = curposindex - i
            if(newindex < 1):
                newindex = newindex + 6
            newpos = rev[newindex]
            if(count[newpos] != 0):
                answer2 = answer2 + 6 - i
                count[newpos] = count[newpos] - 1
                pos = newpos
                i = 100
            i = i + 1
        if(i == 6):
            break

print(answer2)

