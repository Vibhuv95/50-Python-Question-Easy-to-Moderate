# 16. Implement factorial (iterative or recursive).

n = 6#int(input("Enter the Number : "))
# f = 1
# for i in range(1, n+1):
#     f = f * i

# print(f)    

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)
    
print(factorial(n))    