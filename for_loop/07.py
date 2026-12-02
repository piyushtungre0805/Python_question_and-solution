# 7. Calculate and print the factorial of every number from 1 to n.

n = int(input("Enter the Number:"))
factorial = 1
for i in range(1,n+1):
    for j in range(1,i+1):
        factorial *=j
    print(factorial)
    factorial = 1    
    
