# 7. Calculate the sum of all even numbers from 1 up to n.

n = int(input("Enter the number :"))
sum= 0
count = 0
i=1 
while i <=n:
    if i % 2 ==0:
        sum+=i
        count+=1

    i+=1    

print(f"Sum of all even numbers from 1 up to {n}:{sum}\nCount all even number is :{count}")   