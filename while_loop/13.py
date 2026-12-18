# 13. Check whether the given number is a palindrome.

n = int (input("Enter the number :"))

number = n
reverse = 0
while n > 0:
    digit = n % 10 
    reverse = reverse * 10 + digit 
    n = n // 10 

if number == reverse:
    print("Given number is palindrome :",reverse)  
else :
    print ("Given number is not a palindrome ")    

 