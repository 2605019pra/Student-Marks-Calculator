# Student Marks Calculator
# Subjects: Mathematics, Python, Chemistry

maths = int(input("Enter Mathematics marks: "))
python_mark = int(input("Enter Python marks: "))
chemistry = int(input("Enter Chemistry marks: "))

total = maths + python_mark + chemistry
average = total / 3

if average >= 80:
    grade = "A"
elif average >= 60:
    grade = "B"
else:
    grade = "C"

print("\n--- Result ---")
print("Total Marks:", total)
print("Average Marks:", average)
print("Grade:", grade)
