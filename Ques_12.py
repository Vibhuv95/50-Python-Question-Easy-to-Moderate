# 12. Sum of digits. Given an integer, return the sum of its digits (handle negative numbers).

number = input("Enter the Number : ")
a = 0

for ch in number:
    a = a + int(ch)

print(a)