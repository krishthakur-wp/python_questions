students = []

for _ in range(3):
    name = input("Name: ")
    roll = input("Roll: ")
    marks = int(input("Marks: "))

    students.append({"name": name, "marks": marks})

for s in students:
    if s["marks"] >= 40:
        print(s["name"], "Pass")
    else:
        print(s["name"], "Fail")