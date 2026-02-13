string = input('enter the word :')
string = string.replace(" ", "").lower()

reverse = "".join(reversed(string))

if string == reverse:
    print('the word is palindrome')
else:
    print('it is not a palindrome')
