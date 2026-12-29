# Search for a specific number in a list of inputs, and terminate the loop immediately when the number is found.


find_number = 67

# while True:
#     n = int(input("Enter the number:"))
#     if n == 6 :
#         print("you found it!!")
#         break

# --------------------------------

n = [int(x) for x in input("Enter the number:").split()]

for i in n:
    if i == find_number:
        print("found it !!")
        break
    
else:
        print("Your inputed list does not exsits the specific number")
    
