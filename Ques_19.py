# 19. Given a list of integers, return a list with each element squared and sorted (input may contain negatives).

list = [-1, -2, -3, 0, 1, 2]
new_list = []

def sorted_list(list):
    for i in list:
        new_list.append(i**2)
    new_list.sort()
    return new_list

print(sorted_list(list))