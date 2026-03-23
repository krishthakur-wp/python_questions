d = {"A": 90, "B": 80}

d["C"] = 85
d["A"] = 95
del d["B"]

print(d.keys())
print(d.values())
print(d.items())