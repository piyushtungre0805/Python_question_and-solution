# 20. Find and print the sum of all even numbers from 1 up to n.

n = abs(int(input("Enter the number :")))
even_li =[]

for i in range(1,n+1):
    if i % 2 == 0 :
        # print(f"The number {i} i even")
        even_li.append(i)


print(even_li)        

# # ---------------------------------------
# unpacking 
print(*(i for i in range(1,n) if i % 2 ==0 ),sep="\n")