
class Student:
    def __init__(self, student_id, name, course):
        self.student_id = student_id
        self.name = name
        self.course = course

    def __str__(self):
        return f"{self.student_id},{self.name},{self.course}"


class StudentManager:
    FILE_NAME = "students.txt"

    def add_student(self, student):
        with open(self.FILE_NAME, "a") as file:
            file.write(str(student) + "\n")

    def get_all_students(self):
        students = []
        try:
            with open(self.FILE_NAME, "r") as file:
                for line in file:
                    sid, name, course = line.strip().split(",")
                    students.append(Student(sid, name, course))
        except FileNotFoundError:
            pass
        return students

    def search_student(self, student_id):
        for student in self.get_all_students():
            if student.student_id == student_id:
                return student
        return None

    def update_student(self, student_id, new_name, new_course):
        students = self.get_all_students()
        updated = False
        with open(self.FILE_NAME, "w") as file:
            for student in students:
                if student.student_id == student_id:
                    file.write(f"{student_id},{new_name},{new_course}\n")
                    updated = True
                else:
                    file.write(str(student) + "\n")
        return updated

    def delete_student(self, student_id):
        students = self.get_all_students()
        students = [s for s in students if s.student_id != student_id]
        with open(self.FILE_NAME, "w") as file:
            for student in students:
                file.write(str(student) + "\n")


def main():
    manager = StudentManager()
    while True:
        print("\n1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            sid = input("Enter ID: ")
            name = input("Enter Name: ")
            course = input("Enter Course: ")
            manager.add_student(Student(sid, name, course))
            print("Student added successfully.")

        elif choice == "2":
            students = manager.get_all_students()
            if not students:
                print("No records found.")
            for s in students:
                print(s.student_id, s.name, s.course)

        elif choice == "3":
            sid = input("Enter ID to search: ")
            student = manager.search_student(sid)
            if student:
                print(student.student_id, student.name, student.course)
            else:
                print("Student not found.")

        elif choice == "4":
            sid = input("Enter ID to update: ")
            new_name = input("Enter new name: ")
            new_course = input("Enter new course: ")
            if manager.update_student(sid, new_name, new_course):
                print("Student updated successfully.")
            else:
                print("Student not found.")

        elif choice == "5":
            sid = input("Enter ID to delete: ")
            manager.delete_student(sid)
            print("Student deleted if existed.")

        elif choice == "6":
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
