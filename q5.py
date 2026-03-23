lst = ["madam", "hello world", "racecar"]

sorted_lst = sorted(lst, key=len)
print(sorted_lst)

pal = [i for i in lst if i == i[::-1]]
print("Palindromes:", pal)

print([i.replace(" ", "-") for i in lst])