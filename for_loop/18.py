# Print all numbers between a and b that are divisible by 7.

n= int(input("Enter the number :"))
m= int(input("Enter the number :"))

big= max(n,m)
small = min(n,m)
number =[]

# for i in range(small,big+1):
#     if i % 7 == 0:
#         number.append(i)

# print(number)        

# ---------------------------------------------------------------------------------

# using unpacking 

print(*[i for i in range(small,big) if i%7 ==0 ])