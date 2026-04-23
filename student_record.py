def add_student():
    name = input("Enter name: ")
    age = input("Enter age: ")
    course = input("Enter course: ")

    with open("students.txt", "a") as f:
        f.write(f"{name},{age},{course}\n")

    print("✅ Student added!\n")


def view_students():
    try:
        with open("students.txt", "r") as f:
            data = f.readlines()
            if not data:
                print("No records found.\n")
                return

            print("\n--- Student Records ---")
            for line in data:
                name, age, course = line.strip().split(",")
                print(f"Name: {name}, Age: {age}, Course: {course}")
            print()

    except FileNotFoundError:
        print("File not found.\n")


def search_student():
    keyword = input("Enter name to search: ")

    try:
        with open("students.txt", "r") as f:
            found = False
            for line in f:
                name, age, course = line.strip().split(",")
                if keyword.lower() in name.lower():
                    print(f"Found → Name: {name}, Age: {age}, Course: {course}")
                    found = True

            if not found:
                print("Student not found.\n")

    except FileNotFoundError:
        print("File not found.\n")


def main():
    while True:
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice\n")


main()