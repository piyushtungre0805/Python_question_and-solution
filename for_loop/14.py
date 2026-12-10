# Find the HCF (Highest Common Factor) of the given numbers.

n = int(input("enter the number:"))
m = int(input("enter the number:"))

comman_factor = []

if n > m:
    first = m
    last = n 
else :
    last = m
    first = n

for i in range(1,first+1):
    if first % i == 0 and last % i == 0 :
        comman_factor.append(i)


print (f"HCF of given number is :{max(comman_factor)}")

print(comman_factor)
# # ------------------------------------------------------------------------------

# print(max(n,m))