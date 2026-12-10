# Print the cube of each number from 1 to n.

n = int(input("Enter the number:"))

# for i in range(1,n+1):
#     print(f"The cube of given number {i} is : {i**3}")



# # ---------------------------------------------------------------------------------------

# cube = {i:i**3 for i in range (1,n+1)}
# print(cube)


# ----------------------------------------------------------------------------------------
# unpacking

print(*(i**3 for i in range(1,n+1)),sep="\n")

#output is in single line 
print(*(i**3 for i in range(1,n+1)))
