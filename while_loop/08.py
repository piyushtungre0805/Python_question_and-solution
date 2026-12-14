# 8. Calculate the sum of all odd numbers from 1 up to n.

n= int(input("Enter the number :"))
i = 1
sum = 0
while i <= n :
    if i % 2 !=0:
        sum+=i
    i+=1


print (f"Sum of all odd number from 1 to {n}:{sum}")        