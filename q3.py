t = (1, "a", 5, 8.2, 10)

nums = [i for i in t if isinstance(i, (int, float))]
print(nums)

try:
    t[0] = 100
except:
    print("Tuple can't be modified")

t2 = (20, 30)
print(t + t2)