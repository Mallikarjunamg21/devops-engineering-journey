# Starting data: student names are keys and grades are values.
students = {
    "Asha": "A", 
    "Ravi": "B"
}

# Collect the student and grade entered by the user.
name = input("Student name: ").strip()
grade = input("Grade: ").strip()

# Update the grade if the student exists; otherwise add a new student.
if name in students:
    print(f"{name} already exists with grade {students[name]}.")
    print(f"{name} currently has grade {students[name]}.")
    new_grade = input("Enter the updated grade: ").strip()
    # Assigning to this existing key replaces its previous grade.
    students[name] = new_grade
    print(f"{name}'s grade has been updated to {new_grade}.")
else:
    students[name] = grade
    print(f"Student {name} added with grade {grade}.")

# Display every student and grade in the dictionary.
print("Current students and grades:")
for name, grade in students.items():
    print(f"{name}: {grade}")