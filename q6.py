t = (5, 15, 8, 20)

lst = list(t)
lst = [i for i in lst if not (isinstance(i, int) and i < 10)]
t = tuple(lst)

print(t)