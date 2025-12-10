# 17. Check balanced parentheses. Given a string with only '()[]{}', return True if balanced.

string = "[{()}]"

def is_balanced(string):
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}

    for ch in string:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
    return len(stack) == 0

if is_balanced(string):
    print("Balanced")
else:
    print("Not Balanced")