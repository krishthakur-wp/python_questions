s = input()

print("Palindrome:", s == s[::-1])

v = c = d = sp = 0

for i in s:
    if i.isdigit():
        d += 1
    elif i.isalpha():
        if i.lower() in "aeiou":
            v += 1
        else:
            c += 1
    else:
        sp += 1

print(v, c, d, sp)