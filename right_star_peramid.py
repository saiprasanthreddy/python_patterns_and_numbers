row = int(input('enter the row numders:'))

for i in range(1, row+1):
    for j in range(1,i+1):
        print('*',end=" ")
    print()  

for k in range(row-1,0,-1):
        for h in range(1,k+1):
            print('*',end=" ")
        print()              

