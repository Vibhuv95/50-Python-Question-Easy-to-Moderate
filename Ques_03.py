# 3. Two Sum (easy). Given an array of integers and a target, return indices of the two numbers that add up to target.

list = [2, 8, 9, 7, 20, 11]
target = 9

def two_sum(list, target):
     for i in range(len(list)):
          for j in range(i + 1, len(list)):
               if list[i] + list[j] == target:
                    return [i, j]
               
print(two_sum(list, target))               