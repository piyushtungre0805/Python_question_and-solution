# 22. Print the cube of each number from 1 to n.

n = int(input("Enter the number:"))
i= 1

while i <= n:
    cube = 0
    cube = i**3
    print(cube)
    i+=1
