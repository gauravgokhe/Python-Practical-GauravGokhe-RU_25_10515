# Name: Gaurav Gokhe
# Roll Number: RU-25-10515
# Unit: 1
# Question Number: 1.3
# Immutable Student Gradebook Analytics
# Accept details for N students and store them as a nested
# tuple of tuples: (roll_no, name, (m1, m2, m3, m4)).
# Using tuple unpacking and loops, compute each student's
# total, percentage, and letter grade (A/B/C/D/F). Display
# the class topper, lowest scorer, subject-wise averages, count
# of students passing all subjects, and a ranked tuple of
# student names sorted by percentage using formatted output.

n = int(input("Number of students: "))
if n <= 0:
    print("Enter at least one student.")
    exit()

students = ()
for i in range(n):
    roll = input("Roll number: ")
    name = input("Name: ")
    marks = tuple(float(input("Subject " + str(j + 1) + " marks: ")) for j in range(4))
    if any(m < 0 or m > 100 for m in marks):
        print("Marks must be between 0 and 100.")
        exit()
    students += ((roll, name, marks),)

# Assumption: each subject is out of 100; pass mark is 40.
passed = 0
results = []
print(f"{'Roll':12} {'Name':15} {'Total':>8} {'Percent':>9} Grade")
for roll, name, marks in students:
    total = sum(marks)
    percent = total / 4
    grade = "A" if percent >= 80 else "B" if percent >= 70 else "C" if percent >= 60 else "D" if percent >= 40 else "F"
    if min(marks) >= 40:
        passed += 1
    else:
        grade = "F"
    results.append((name, percent))
    print(f"{roll:12} {name:15} {total:8.1f} {percent:8.2f}% {grade}")

ranked = sorted(results, key=lambda x: x[1], reverse=True)
print("Topper:", ranked[0])
print("Lowest scorer:", ranked[-1])
for j in range(4):
    total = 0
    for roll, name, marks in students:
        total += marks[j]
    print(f"Subject {j + 1} average: {total / n:.2f}")
print("Passing all subjects:", passed)
print("Ranked names:", tuple(name for name, percent in ranked))
