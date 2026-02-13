row = int(input('enter the numbers of rows:'))

for i in range(1,row+1):
    for j in range(1,row-i+1):
        print(end=" "  )
    for star in range(1,i+1):
        print('*',end=" ")    
    print()    
    