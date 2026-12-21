# 19. Print the Fibonacci series up to n terms.
n = int(input("Enter the terms:"))
Number = 0 
next= 1
i = 1
print(Number)
print(next)
while i <= (n-2):

    next_number = Number + next 
    print(next_number)

    Number = next 
    next = next_number

    i+=1

