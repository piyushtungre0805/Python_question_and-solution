# 15. Check whether the given number is an Armstrong number.

# Example: 153

# 153 mein 3 digits hain:

# 1³ = 1
# 5³ = 125
# 3³ = 27

# 1 + 125 + 27 = 153

# 0 → Armstrong
# 1 → Armstrong
# 153 → Armstrong
# 370 → Armstrong
# 371 → Armstrong
# 407 → Armstrong
# ----------------------------------------------------------------------------------------------

n = int (input ("Enter the number :"))
original = n 
armstrong = 0 
while n > 0 :
    digit = n % 10
    armstrong += digit ** 3
    n = n // 10 

if  original == armstrong:
    print ("Given number is Armstrong number")   
else :
    print("Not a Amstrong Number ") 

# ----------------------------------------------------------------------------------


# for overall armstrong number Chat gpt answer 

# n = int(input("Enter the number: "))

# original = n
# temp = n
# count = 0
# armstrong = 0

# # Count digits
# while temp > 0:
#     count += 1
#     temp = temp // 10

# # Calculate Armstrong sum
# temp = n

# while temp > 0:
#     digit = temp % 10
#     armstrong += digit ** count
#     temp = temp // 10

# if original == armstrong:
#     print("Given number is Armstrong number")
# else:
#     print("Not an Armstrong Number")

#  --------------------------------------------------------------   

# def armstrongNumber(n):
#     # n = int (input ("Enter the number :"))
#     original = n 
#     armstrong = 0 
#     while n > 0 :
#       digit = n % 10
#       armstrong += digit ** 3
#       n = n // 10 

#     if  original == armstrong:
#          print (f"Given number is Armstrong number:{armstrong}")   
#     else :
#       print("Not a Amstrong Number ")    


# list = [0, 1 , 34, 153, 137, 370 , 371, 407]
# for i in list :
#    armstrongNumber(i)