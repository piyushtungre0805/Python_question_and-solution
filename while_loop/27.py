# 27. Find the LCM (Least Common Multiple) of two given numbers.

a = int(input("Enter the first number:"))
b = int(input("Enter the last number:"))

i = 1
while True:
    if (a*i) % b == 0:
        lcm = a*i
        break
    i+=1


print(lcm)   
