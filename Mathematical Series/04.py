# Print the first n terms of an arithmetic progression for the given first term and common difference.


# n = int(input("Enter the number: "))
# first = int(input("Enter the First term: "))
# common_difference = int(input("Enter common difference: "))


# current = first

# for i in range(n):
#     if i ==0:
#         print(current,end=" ")
#     else:
#         current = current + common_difference
#         print(current,end=" ")

# --------------------------------------------------------
n = int(input("Enter the number of terms: "))
first = int(input("Enter the First term: "))
common_difference = int(input("Enter common difference: "))

for i in range(n):
    term = first + (i * common_difference)
    print(term, end=" ")