# 10. Print the Fibonacci series up to the required number of terms.

n = int (input("Enter the number:"))
first = 0
second = 1
third = first + second
print(first)
print(second)
print(third)
for i in range(4,n+1):
    # next = result
    # result = result + next

    next = second + third
    second = third
    third = next 

    
    print(next)
    

    
