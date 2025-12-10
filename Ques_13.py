# 13. Count occurrences. Given a list and a value, count how many times the value appears.

list = [2, 3, 4, 5, 2, 2, 2, 1, 3]
target_value = 2

count = 0
for num in list:
    if num == target_value:
        count += 1

print(count)