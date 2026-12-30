# Skip all odd numbers and print only the even numbers.

n = int(input("Enter a number: "))

if n <= 0 :
    print("Enter a positive")
        
else:
        for i in range(1,n+1): 
            if i % 2 == 0:
                continue
            else:
                print(i)    