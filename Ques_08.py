# 8. Check if two strings are anagrams (case-insensitive).

n = input("Enter the String 1: ").lower()
m = input("Enter the String 2: ").lower()

def is_anagram(n, m):
    if ''.join(sorted(n)) == ''.join(sorted(m)):
        return "Anagram"
    else:
        return "Not Anagram"

print(is_anagram(n, m))
