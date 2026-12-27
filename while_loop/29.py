# 29. Find the largest digit in the given number.

n = int(input(" Enter the numnber :"))
lagrest = 0
while n > 0 :
    digit = n % 10 
    if digit > lagrest:
         lagrest = digit

    n = n // 10

print(lagrest)        
        
