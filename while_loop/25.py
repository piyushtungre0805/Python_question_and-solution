# 25. Find and print the sum of all factors of the given number.

n = int(input("Enter the number:"))
i = 1 
sum =0 
while i <= n :
    if n % i ==0 :
        sum += i
        print(i)
    i+=1    
print("Sum of all factors of a given number is ",sum)    