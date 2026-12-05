from collections import deque

def button1(a):
    return a * 7

def button2(a):
    return a * 9

def button3(a):
    return a // 10

def button4(a):
    line = str(a)
    line = line.replace("0", "9")
    return (int(line))

def button5(a):
    return a // 3

def button6(a):
    line = str(a)
    line = line.replace("1", "9")
    return (int(line))

def button7(a):
    if(a < 8):
        return a
    biggest = 0
    while 8**biggest < a:
        biggest += 1
    biggest = biggest
    construct = ""
    for i in range(biggest, -1, -1):
        dig = int(a / 8 ** i)
        a = a - dig * 8 ** i
        construct = construct + str(dig)
        
    return int(construct)

def button8(a):
    if(a == 0):
        return 3
    else:
        line = str(a)
        line = line + "3"
        return int(line)

def button9(a):
    if(a == 0):
        return 5
    else:
        line = str(a)
        line = line + "5"
        return int(line)

def doandcheck(a, btn):
    val = btn(a)
    if(val > 9999):
        return a
    else:
        return val
    
buttons = [button1, button2, button3, button4, button5, button6, button7, button8, button9]

numbers = {0}

visited = {0}
queue = deque()
queue.append(0)

for btn1 in buttons:
    a1 = 0
    a1 = doandcheck(a1, btn1)
    numbers.add(a1) 
    for btn2 in buttons:
        a2 = a1
        a2 = doandcheck(a2, btn2)
        numbers.add(a2)
        for btn3 in buttons:
            a3 = a2
            a3 = doandcheck(a3, btn3)
            numbers.add(a3)

while len(queue) > 0:
    a = queue.popleft()
    for btn in buttons:
        val = doandcheck(a, btn)
        if(val not in visited):
            visited.add(val)
            queue.append(val)


# print(numbers)
# print(sum(numbers))
# 
print(visited)
print(sum(visited))
print(button7(8))

