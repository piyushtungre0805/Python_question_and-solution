# 6. Calculate and print the factorial of a given number.

n = int(input("Enter the number:"))
factorial = 1
# for i in range (1,n+1):
#     factorial = factorial * i

# print(factorial) 

# ---------------------------------------------------------------------------------------------

# for i in range (n,0,-1):
#     factorial *=i

# print(factorial)


# ----------------------------------------------------------------------------------------------

for i in range(n-1,0,-1):
    factorial *= n 
    n = i

print(factorial)    