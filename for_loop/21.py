# 21. Find and print the sum of all odd numbers from 1 up to n.

n = abs(int(input("Enter the number :")))
odd_li =[]

for i in range(1,n+1):
    if i % 2 != 0 :
        
         odd_li.append(i)


print(odd_li)        


#using unpacing concept
print(*(i for i in range(1,n) if i % 2 !=0 ),sep="\n")
