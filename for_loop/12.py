#  Print all factors of the given number.

n = int(input("Enter the number:"))

for i in range(1,n+1):
    if n % i == 0:
        print(f"factor of a given number {n} is : {i}")