
records = {}

while True:
    print("A, Add students record")
    print("V, View all records")
    print("S, Search student record")
    print("Q, Quit")

    choice = input("Enter your choice (A/V/S/Q): ").lower()

    if choice == "a":
        name = input("Enter your name: ")
        roll_no = input("Enter your Roll number: ")
        marks = input("Enter student marks: ")

        records[roll_no] = {"Name": name, "Marks": marks}
        print("Student record added Successfully!")

    elif choice == "v":
        if not records:
            print("No students record found.")

        else:
            for roll_no, details in records.items():
                print(f"Roll No: {roll_no} | Name: {details['Name']} | Marks: {details['Marks']}")

    elif choice == "s":
        search_roll = input("Enter Roll Number to search: ")
        student = records.get(search_roll)

        if student:
            print(f"Record Found: Roll No: {search_roll} | Name: {student['Name']} | Marks: {student['Marks']}")

        else:
            print("Record Not Found.")

    elif choice == "q":
        print("Exiting program. Goodbye!")
        break

    else:
        print("Invalid choice! Please select A, V, S or Q.")
