row = int(input('enter the number:'))

for i in range(1, row+1):
    for j in range(1,i+1):
        # for j in range(1, row-i+2) this is for the reverse right tringle    
        sq=i*j
        print(sq,end=" ")
    print()    