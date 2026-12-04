# Find and print the sum of the Fibonacci series.

n = int(input("Enter your number :"))
first=0
second=1
third = first + second
sum_of_all= first + second + third
for i in range (4,n+1):

    next = third + second 
    second = third
    third = next 
    

    sum_of_all += next

print(sum_of_all)
