# Find and print the sum of the first n even numbers.

n = int(input("Enter the number: "))
total = 0
# for i in range(1,n+1):
#     if i % 2 == 0:
#         total+=i

# print(total)        
# -------------------------------------------------------
for i in range(2,n+1,2):
    
        total+=i

print(total)  
# -----------------------------------------------------
# formula base solution

# print((n//2)*((n//2)+1))


