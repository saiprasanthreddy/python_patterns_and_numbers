rang = int(input('enter the number range for the prime number :'))
p_count=0
no_count=0
notprime_count = [0]
prime_count = [0]
for i in range(1,rang+1):
    if i<=1:
        no_count+=1
        notprime_count.append(i)
       
    elif i > 1:
        for j in range(2,i):
            if i % j ==0 :
                no_count+=1
                notprime_count.append(i)
              
                break
        else:
                p_count+=1
                prime_count.append(i)
             

print("not prime ",notprime_count)
print("count of non prime numbers :",no_count)
print("prime numder",prime_count)
print("count of prime numbes :",p_count)



