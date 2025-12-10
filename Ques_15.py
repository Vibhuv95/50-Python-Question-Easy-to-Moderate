# 15. Generate all permutations of a short string (no duplicates in input).
string = input("Enter the string : ")

def permute(s, left, right):
    if left == right:
        print(''.join(s))
    else:
        for i in range(left, right + 1):

            s[left], s[i] = s[i], s[left]

            permute(s, left+1, right)

            s[i], s[left] = s[left], s[i]


# string = "ABF"
(permute(list(string), 0, len(string) - 1))