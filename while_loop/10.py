# 10. Find and print the product of all digits of a given number.

n= int(input("Enter the number :"))

product = 1
while n > 0 :
     digit = n%10 # remeder last digit dega 
     product*=digit # usko product lege 
     n = n // 10 # floor division jaise 10 / 3 kiya to dividon me 3.33 aayega to // kya kart hai ki point ke baad vale number ko remove kar deta hai 
     

print(product)      