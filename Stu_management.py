students = []

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        name = input("Enter Name: ")
        marks = int(input("Enter Marks: "))

        student = {
            "name": name,
            "marks": marks
        }

        students.append(student)

        print("Student Added Successfully!")

    elif choice == "2":

        if len(students) == 0:
            print("No students found.")

        else:
            print("\nStudent Records:")
            for student in students:
                print(f"Name: {student['name']}, Marks: {student['marks']}")

    elif choice == "3":

        name = input("Enter Name to Search: ")

        found = False

        for student in students:
            if student["name"].lower() == name.lower():
                print(f"Name: {student['name']}")
                print(f"Marks: {student['marks']}")
                found = True
                break

        if not found:
            print("Student Not Found!")

    elif choice == "4":

        name = input("Enter Name to Delete: ")

        found = False

        for student in students:
            if student["name"].lower() == name.lower():
                students.remove(student)
                print("Student Deleted Successfully!")
                found = True
                break

        if not found:
            print("Student Not Found!")

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")