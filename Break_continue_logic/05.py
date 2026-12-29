# Keep taking numbers from the user and print them until a negative number appears, then stop the loop.


while True :
    n = int(input("Enter the number:"))
    print(n)
    if n < 0 :
        break