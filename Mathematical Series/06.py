# Print the Fibonacci series up to the required number of terms.
n = int(input("Enter the number: "))
first = 0
second = 1
for i in range(n):
    print(first)
    third = first + second
    first= second
    second = third