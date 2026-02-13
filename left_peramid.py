row = int(input("Enter number of rows: "))

# Top half
for i in range(1, row + 1):
    for space in range(row - i):
        print(" ", end=" ")
    for star in range(i):
        print("*", end=" ")
    print()

# Bottom half
for i in range(row - 1, 0, -1):
    for space in range(row - i):
        print(" ", end=" ")
    for star in range(i):
        print("*", end=" ")
    print()
