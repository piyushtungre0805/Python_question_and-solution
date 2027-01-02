# Print the first n terms of a geometric progression for the given first term and common ratio.

n =int(input("Enter the number: "))
first_term = int(input("Enter the first term: "))
comman_ratio = int(input("Enter the comman ratio: "))

for i in range(n):
    term = first_term * (comman_ratio ** i)
    print(term)