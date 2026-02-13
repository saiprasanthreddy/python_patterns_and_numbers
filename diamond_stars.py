rows= int(input('enter the row num:'))

for j in range(1,rows+1):
    for sp in range(1,rows-j+1):
        print(end=" ")
    for st in range(j):
        print('*',end=" ")
    print(" ")        




for i in range(rows-1,0,-1):
    for space in range(1,rows-i+1):
        print(end=" ")
    for star in range(i):
        print('*',end=" ")

    print('')    
            


