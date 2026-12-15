# Student names map to grades.
students = {
    "Asha": "A", 
    "Ravi": "B"
}

# Repeat until the user exits.
while True:
    print("\n1. Add student")
    print("2. Update grade")
    print("3. Show all grades")
    print("4. Exit")

    choice = input("Choose 1-4: ").strip()

    if choice == "1":
        # Add a student.
        name = input("Student name: ").strip()
        if name in students:
            print(f"{name} already exists with grade {students[name]}.")
        else:
            grade = input("Grade: ").strip()
            students[name] = grade
            print(f"Student {name} added with grade {grade}.")

    elif choice == "2":
        # Update a grade.
        name = input("Student name: ").strip()
        if name in students:
            print(f"{name} currently has grade {students[name]}.")
            new_grade = input("Enter the updated grade: ").strip()
            students[name] = new_grade
            print(f"{name}'s grade has been updated to {new_grade}.")
        else:
            print(f"{name} not found. Add the student first. By Choosing option 1.")

    elif choice == "3":
        # Show all grades.
        for name, grade in students.items():
            print(f"{name}: {grade}")

    elif choice == "4":
        # Exit the loop.
        print("Goodbye! Sabka saath, sabka vikas!")
        break

    else:
        print("Choose a valid option.")