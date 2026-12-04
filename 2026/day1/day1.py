with open('input.txt', 'r') as file:
    a = [int(line.strip()) for line in file]

dic = {}

for i in range(len(a)):
    if(dic.get(a[i])):
        dic[a[i]] = dic.get(a[i]) + 1
    else:
        dic[a[i]] = 1

print(dic)

answer = 1
for i in range(3):
    m = min(dic, key=dic.get)
    answer = m * answer
    dic.pop(m)

print(answer) 