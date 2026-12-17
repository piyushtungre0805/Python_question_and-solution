18# 12. Reverse the given number and print the reversed value.


# using list but without list ot is possible 
# n = int (input("Enter the number :"))

# revers = []

# while n > 0:
#     digit = n % 10 
#     revers.append(digit)
#     n = n // 10 

# print(revers)


n = int (input("Enter the number :"))
reverse = 0

while n > 0:
    digit = n % 10 
    reverse = reverse * 10 + digit 
    n = n // 10 


print(reverse)    