n = int(input("Enter terms: "))

a, b = 0, 1

if n <= 0:
    print('please enter the positive number')

for i in range(n):
    print(a, end=" ")
    a, b = b, a + b
