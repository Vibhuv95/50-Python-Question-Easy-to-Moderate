# 5. Count vowels. Given a string, return the number of vowels (a, e, i, o, u) it contains.

string = "My name is Harry and this is my Data Science course."
vowels = ['a', 'e', 'i', 'o', 'u']
c = 0

# s = string.lower()
# for v in vowels:
#     c += s.count(v)

# print(c)

for ch in string:
    if ch in "aeiou":
        c += 1

print(c)
