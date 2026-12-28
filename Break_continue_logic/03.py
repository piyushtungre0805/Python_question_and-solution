# Take 5 numbers as input, skip any number that is 0 using continue, and calculate the sum of the remaining numbers.

sum_of_input=0
for i in range(5):
    n = int(input("Enter the Number:"))
    if n == 0:
        continue 
    sum_of_input+=n
print(f"Sum of all input :{sum_of_input}")    