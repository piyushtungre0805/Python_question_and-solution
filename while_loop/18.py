# 18. Check whether the given number is a prime number.

n = int(input("Enter the number:"))

i = 2
is_prime = True

while i < n :  

      if n % i == 0 :
            is_prime=False
            break
      i+=1

if is_prime == False :
      print(f"{n} is not a prime number ")
else:
      print(f"{n} is a prime number ") 