students = ["Rahul", "Anita", "Kiran", "Rahul", "Vijay"]

print(students)

students.append("Neha")
students.remove("Kiran")
students.sort()

print(students)

marks = (85, 90, 78, 92)
print(marks)

unique_students = set(students)
print(unique_students)

set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print(set1 | set2)
print(set1 & set2)
print(set1 - set2)

for name in students:
    print(name)

for m in marks:
    print(m)

for s in unique_students:
    print(s)
