students = {}

name = input("Enter name: ")
marks = list(map(int, input("Enter marks: ").split()))

students[name] = marks

avg = sum(marks)/len(marks)
print("Average:", avg)

topper = max(students, key=lambda x: sum(students[x]))
print("Topper:", topper)