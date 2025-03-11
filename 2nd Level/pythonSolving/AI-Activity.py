
student_name = input("Enter the Student Name: ")

a = []
b = []
c = []
d = []



while True:
    subject = input("Enter Subject Name: ")
    subject_grade = float(input("Enter Grade: "))

    ranking  = ""
    if subject_grade >= 91:
        ranking = 'A'
    elif subject_grade >= 81:
        ranking = 'B'
    elif subject_grade >= 75:
        ranking = 'C'
    else:
        ranking = 'F'

    if not a:
        a.extend([subject, ranking])
    elif not b:
        b.extend([subject, ranking])
    elif not c:
        c.extend([subject, ranking])
    elif not d:
        d.extend([subject, ranking])
    ans = input("Do you want to add another subject (Y/n): ")

    if ans != "Y" or "y":
        break

print("Summary")
print(a)
print(b)
print(c)
print(d)