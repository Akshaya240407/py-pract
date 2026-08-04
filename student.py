class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")


# Derived class: Student
class Student(Person):
    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    def display(self):
        super().display()
        print(f"Student ID: {self.student_id}")
        print(f"Course: {self.course}")


# Derived class: Teacher
class Teacher(Person):
    def __init__(self, name, age, employee_id, subject):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.subject = subject

    def display(self):
        super().display()
        print(f"Employee ID: {self.employee_id}")
        print(f"Subject: {self.subject}")


# Create objects
student = Student("Alice", 20, "S101", "Computer Science")
teacher = Teacher("Mr. John", 40, "T201", "Mathematics")

# Display details
print("Student Details:")
student.display()

print("\nTeacher Details:")
teacher.display()