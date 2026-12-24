# 23. Print all numbers between a and b that are divisible by 7.

starting = int(input("Enter the number:"))
ending = int(input("Enter the number:"))
n= starting
while n <= ending:
     if n % 7 == 0 :
          print(f"{n} is divisible by 7 ")
     n += 1      
    