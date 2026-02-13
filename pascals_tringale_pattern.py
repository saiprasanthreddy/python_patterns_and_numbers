from math import factorial

rows  = int(input("enter the no of rows:"))

for i in range(rows):
    for j in range(1,rows-i):
        print(end=" ")

    for ps in range(i+1):
        ncr = factorial(i) // (factorial(ps)*factorial(i-ps))
        print(ncr,end=" ")
    print(" ")       