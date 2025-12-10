# 6. Find maximum product of two numbers in an array. Return the product.

arr = [3, 4, 5, 6, 8]
arr = list(map(int, input("Enter the Number")))
product = []

def max_prod(arr):
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            a = arr[i] * arr[j]
            product.append(a)
            return a

print(max_prod(arr))