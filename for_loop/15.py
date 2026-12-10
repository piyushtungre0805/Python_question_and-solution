# Find the LCM (Least Common Multiple) of the given numbers.

n = int(input("Enter the number:"))
m = int(input("Enter the number:"))

# big = max(n,m)
small = min(m,n)

for i in range(small,(n*m)+1):
    if i % n == 0 and i % m == 0 :
        print(f"LCM of given number is : {i}")
        break
     