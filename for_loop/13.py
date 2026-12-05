# Find and print the sum of all factors of the given number.

n = int(input("enter the number :"))
sum_of_all_factor = 0

for i in range (1,n+1):
    if n % i == 0 :
        print(f"factor of a given number {n} is : {i}")
        sum_of_all_factor += i

print(f"The sum of all factor of a given number {n} is {sum_of_all_factor}")        