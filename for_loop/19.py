#  Find and print the sum of the first n natural numbers.

n= int(input("Enter the number :"))

n = abs(n)
sum_naturl_number= 0

for i in range(1,n+1):
    sum_naturl_number+=i
print(sum_naturl_number)    

# ---------------------------------------------------

print(sum(range(1, n+1)))

# ------------------------------------------------------

# best mathematical formula 

print(n*(n+1)//2)