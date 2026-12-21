# 20. Find and print the sum of the Fibonacci series up to n terms.

n = int(input("Enter the Number:"))
First=0 
Second =1
sum = First+Second
i = 1
print(First)
print(Second)

while i <= (n-2):
    next = First+Second
    sum+= next 

    First = Second
    Second = next
    print(next)

    i+=1

print("Sum is :",sum)
