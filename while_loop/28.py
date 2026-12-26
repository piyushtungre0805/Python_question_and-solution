# 28. Find the smallest digit in the given number.

n = int(input("Enter the number:"))

smallest= 9
while n>0 :
      digit= n % 10 

      if digit < smallest:
           smallest= digit 
      n = n // 10 
 
print(smallest)

# ------------------------------------------------------------------------------------------------------------

# n = int(input("Enter the number:"))
# list =[]
# while n>0:
#     digit = n % 10 
#     list.append(digit)
#     n= n// 10

# list.sort()
# print(list[0])





    

            