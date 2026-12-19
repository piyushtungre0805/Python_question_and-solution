# 16. Check whether the given number is a Perfect number.

n = int(input("Enter the number: "))

original = n
perfect = 0
temp = 1

while temp < n:
      if n % temp == 0 :
         perfect += temp 
      temp += 1

    
if original == perfect:
    print("Given number is Prefect number")
else:
    print("Not an Prefect Number")
