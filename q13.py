s = input()

for ch in s:
    if s.count(ch) == 1 and ch.isalnum():
        print(ch, end="")
        break
else:
    print("No such character")