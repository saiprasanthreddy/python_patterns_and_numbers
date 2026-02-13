num = int(input('entere the 3 digit numer:'))

sum =0
temp = num 

while temp > 0:
    digit = temp % 10
    sum += digit**3 
    temp //= 10

if num == sum :
    print('the number is amstrong')

else:
    print('the given number is not an amstrong')    