# # 26. Find the HCF (Highest Common Factor) of two given numbers.

n = int(input("Enter the nummber:"))
m = int(input("Enter the nummber:"))
i = 1 
comman_factor = []
if n > m:
    last = n
    first = m
else:
    last = m
    first = n

while i <=first:
    if first % i == 0 and last % i ==0 :
        comman_factor.append(i)
    i+=1

# print(comman_factorial[-1])    
print(comman_factor[len(comman_factor) - 1])