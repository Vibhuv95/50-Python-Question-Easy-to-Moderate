# 10. Find the first non-repeating character in a string. Return its index or -1 if none.

string = input("Enter the String : ")

def non_repeat_char(string):
    for char in string:
        if string.count(char) == 1:
            a = char
            return string.find(a)
    return -1

print(non_repeat_char(string))