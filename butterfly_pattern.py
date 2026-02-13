row=int(input('enter the no of rows :'))
#upper pattern
for i in range(1,row+1):
    for ls in range(i):
        print('*',end="")
    for space in range(2*(row-i)):
        print(end=" ")
    for rs in range(i):
        print("*",end="")
    print(" ")
#lower pattern
for b in range(row-1,0,-1):
    for ls in range(b):
        print('*',end="")
    for space in range(2*(row-b)):
        print(end=" ")
    for rs in range(b):
        print("*",end='')
    print(" ")            