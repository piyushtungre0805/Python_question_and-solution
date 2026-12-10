# Print the square of each number from 1 to n.

n = int(input("Enter the number :"))

for i in range(1,n+1):
    print(f"Square of {i} is : {i**2}")



# -----------------------------------------------------------------------------------
square = [x**2 for x in range(1,n+1)]    
print(square)

# --------------------------------------------------------------------------------
square = {i:i**2 for i in range(1,i+1)}
print(square)

print(*(i**2 for i in range(1,n+1)))