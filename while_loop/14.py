# 14. Find and print the sum of digits of the given number.

n = int (input("Enter the number :"))
total_number = 0
while n> 0:
     digit = n % 10 
     total_number += digit 
     n = n // 10 

print(total_number)