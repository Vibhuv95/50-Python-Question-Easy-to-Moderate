# 9. Move all zeros to the end of an array while maintaining the relative order of non-zero elements.

arr = [0, 3, 0, 5, 8, 0, 2]

# a = arr.count(0)
# # print(a)
# list = []

# for i in range(len(arr)):
#     if arr[i] != 0:
#         list.append(arr[i])

# list += [0] * a
# print(list)

new_list = [i for i in arr if i != 0] + ([0] * arr.count(0))
print(new_list)