# 11. Count and print the total number of digits in a given number.
  
n = int (input("Enter the number :"))

n = abs(n)
count = 0 

if n == 0 :
      count = 1 
else : 
       while n> 0:
          digit = n % 10 
          count += 1
          n = n // 10    
     
print(count)     