
student = {}

while True:
    print("\n----- STUDENT MANAGER APP -----")
    print("1. Add Student")
    print("2. View Students")
    print("3. Check Result")
    print("4. Exit")

    choice = input("Enter your choice: ")

    # 1. Add Student
    if choice == "1":
        name = input("Enter Student Name: ")
        marks = int(input("Enter Marks: "))

        student[name] = marks
        print(f"{name} Successfully Added!")

    # 2. View Students
    elif choice == "2":
        if not student:
            print("No student found!")
        else:
            for name, marks in student.items():
                print(name, ":", marks)

    # 3. Check Result
    elif choice == "3":
        name = input("Enter Student Name: ")

        if name in student:
            marks = student[name]

            if marks >= 40:
                print("PASS")
            else:
                print("FAIL")
        else:
            print("Student Not Found!")

    # 4. Exit
    elif choice == "4":
        print("Exiting...")
        break

    else:
        print("Invalid Input!")
