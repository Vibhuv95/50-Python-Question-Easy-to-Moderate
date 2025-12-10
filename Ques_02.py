# 2. Check palindrome. Given a string, return True if it's a palindrome (case-insensitive, ignore non-alphanumeric characters).

text = input("Enter the Text : ")

def palindrone(text):
    a = text.lower()
    b = a[::-1]

    if b == a:
        return True
    else:
        return False
    
print(palindrone(text))    
