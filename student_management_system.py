class Student:
    def __init__(self, student_id, student_name, email, grades=None, courses=None):
        self.id_name = (student_id, student_name)
        self.email = email
        self.grades = grades if grades else {}
        self.courses = courses if courses else set()

    def __str__(self):
        return (
            f"\nID: {self.id_name[0]}"
            f"\nName: {self.id_name[1]}"
            f"\nEmail: {self.email}"
            f"\nCourses: {', '.join(self.courses) if self.courses else 'None'}"
            f"\nGrades: {self.grades if self.grades else 'No grades yet'}"
        )

    def calculate_gpa(self):
        """Calculate GPA from grades"""
        if not self.grades:
            return "No grades available."

        total = 0
        for score in self.grades.values():
            if score >= 90:
                gpa = 4.0
            elif score >= 80:
                gpa = 3.0
            elif score >= 70:
                gpa = 2.0
            elif score >= 60:
                gpa = 1.0
            else:
                gpa = 0.0
            total += gpa

        return round(total / len(self.grades), 2)


class StudentRecords:
    def __init__(self):
        self.students = []

    def add_student(self):
        student_id = input("Enter Student ID: ")
        name = input("Enter Student Name: ")
        email = input("Enter Email: ")
        new_student = Student(student_id, name, email)
        self.students.append(new_student)
        print("Student added successfully!\n")

    def update_student(self):
        student_id = input("Enter Student ID to update: ")
        for s in self.students:
            if s.id_name[0] == student_id:
                print("Leave blank if you don't want to change the value.")
                email = input("Enter new email: ")
                if email:
                    s.email = email

                add_grade = input("Add grade? (yes/no): ").lower()
                if add_grade == "yes":
                    subject = input("Enter subject: ")
                    score = int(input("Enter score: "))
                    s.grades[subject] = score

                add_course = input("Add course? (yes/no): ").lower()
                if add_course == "yes":
                    course = input("Enter course name: ")
                    s.courses.add(course)

                print("Student updated successfully!\n")
                return
        print("Student not found.\n")

    def delete_student(self):
        student_id = input("Enter Student ID to delete: ")
        for s in self.students:
            if s.id_name[0] == student_id:
                self.students.remove(s)
                print("Student deleted successfully!\n")
                return
        print("Student not found.\n")

    def enroll_course(self):
        student_id = input("Enter Student ID to enroll in course: ")
        for s in self.students:
            if s.id_name[0] == student_id:
                course = input("Enter course name: ")
                s.courses.add(course)
                print(f"{s.id_name[1]} enrolled in {course} successfully!\n")
                return
        print("Student not found.\n")

    def search_student(self):
        student_id = input("Enter Student ID to search: ")
        for s in self.students:
            if s.id_name[0] == student_id:
                print(s)
                print(f"GPA: {s.calculate_gpa()}\n")
                return
        print("Student not found.\n")

    def search_by_name(self):
        name = input("Enter name to search: ")
        found = False
        for s in self.students:
            if name.lower() in s.id_name[1].lower():
                print(s)
                print(f"GPA: {s.calculate_gpa()}\n")
                found = True
        if not found:
            print("No matching student found.\n")

    def display_all(self):
        if not self.students:
            print("No student records available.\n")
        else:
            for s in self.students:
                print(s)
                print(f"GPA: {s.calculate_gpa()}")
                print("-" * 40)

def main():
    records = StudentRecords()

    while True:
        print("""

 STUDENT RECORDS MANAGEMENT
1. Add Student
2. Update Student
3. Delete Student
4. Enroll in Course
5. Search Student by ID
6. Search Student by Name
7. Display All Students
8. Exit

""")

        choice = input("Enter choice (1-8): ")

        if choice == "1":
            records.add_student()
        elif choice == "2":
            records.update_student()
        elif choice == "3":
            records.delete_student()
        elif choice == "4":
            records.enroll_course()
        elif choice == "5":
            records.search_student()
        elif choice == "6":
            records.search_by_name()
        elif choice == "7":
            records.display_all()
        elif choice == "8":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.\n")


if __name__ == "__main__":
    main()
