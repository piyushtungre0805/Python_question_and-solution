# 17. Print all prime numbers between 1 and 100.

n=1 
while n <= 100 :
    if n == 1:
        print(f"{n} is a positive integer")

    elif n==2 or n==3 or n==5 or n==7 or n==11:
        print(f"{n} is a Prime Number")   
    
    elif n%2==0 or n%3==0 or n%4==0 or n%5==0 or n%7==0 or n%9==0 or n%11==0 :
        print(f"{n} is a not Prime Number")
        
    else:
        print(f"{n} is a Prime Number")    
    n+=1
    





# ---------------------------------------------------------------------------------

n = 2

# Jab tak n ki value 100 se chhoti hai,
# tab tak numbers ko check karte rahenge
while n < 100:

    # Starting mein maan lete hain ki n prime hai
    is_prime = True

    # Divisibility check 2 se start karenge
    i = 2

    # i ko n se chhote numbers tak check karenge
    while i < n:

        # Agar n, i se completely divide ho gaya
        # toh n prime nahi hai
        if n % i == 0:

            # Prime nahi hai, isliye False kar diya
            is_prime = False

            # Divisor mil gaya, ab aur check karne ki zarurat nahi
            break

        # Agar divide nahi hua,
        # toh next number se check karenge
        i += 1

    # Agar poori checking ke baad bhi is_prime True hai
    # iska matlab koi divisor nahi mila
    if is_prime:
        print(f"{n} is a Prime Number")

    # Ab next number check karo
    n += 1