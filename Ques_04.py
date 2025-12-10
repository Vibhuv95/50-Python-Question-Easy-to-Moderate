# 4. Remove duplicates from a list while preserving order. Return the new list.

list = [1, 2, 2, 1, 3]
remaining_list = []
 
for item in range(len(list)):
    if list[item] not in remaining_list:
        remaining_list.append(list[item])

print(remaining_list)