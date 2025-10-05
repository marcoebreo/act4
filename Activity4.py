import os

class RegStudent:
    def inputofile(self, stuno: int, Lname: str, mname: str, prog: str, age: int, gender: str, bday: str, cno: str,
                   filename: str = "students.txt"):
        directory = r"E:\Administrator\Documents"

        file_path = os.path.join(directory, filename)

        with open(file_path, "w") as file:
            student_data = f"{stuno},{Lname},{mname},{prog},{age},{gender},{bday},{cno}\n"
            file.write(student_data)
        print(f"Student {stuno} data saved successfully to {file_path}")

class DisplayRec:
    def open_records(self, filename: str = "students.txt"):
        directory = r"E:\Administrator\Documents"
        file_path = os.path.join(directory, filename)

        with open(file_path, 'r') as file:
            records = file.readlines()
            for record in records:
                print(record.strip())

if __name__ == "__main__":
    student = RegStudent()
    display = DisplayRec()

    while True:
        print("\n1. Register Student\n2. Open Student Record\n3. Exit")
        choice = input("Enter Your Choice: ")

        if choice == "1":
            stuno = int(input("Enter student number: "))
            Lname = input("Enter last name: ")
            mname = input("Enter middle name: ")
            prog = input("Enter program: ")
            age = int(input("Enter age: "))
            gender = input("Enter gender: ")
            bday = input("Enter birthday: ")
            cno = input("Enter contact number: ")

            student.inputofile(stuno, Lname, mname, prog, age, gender, bday, cno)

        elif choice == "2":
            display.open_records()

        else: choice == "3"
        print("Exiting program.")
        break