# 14. Check if a number is prime.

n = float(input("Enter the Number : "))

is_prime = True

if n < 2:
    is_prime = False
else:
    for i in range(2, int(n**1/2) + 1):
        if n % i == 0:
            is_prime = True
        else:
            is_prime = False

if is_prime:
    print("Prime")
else:
    print("Not Prime")                    