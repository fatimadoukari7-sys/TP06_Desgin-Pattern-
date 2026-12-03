# Subject
class Department:

    def __init__(self):
        self.students = []

    # Register a student
    def attach(self, student):
        self.students.append(student)

    # Unregister a student
    def detach(self, student):
        self.students.remove(student)

    # Notify all students
    def notify(self, post):
        for student in self.students:
            student.update(post)

    # Publish a new post
    def publish_post(self, post):
        print("\nNew Post Published:", post)
        self.notify(post)


# Observer
class Student:

    def __init__(self, name):
        self.name = name

    # Receive notification
    def update(self, post):
        print(self.name, "received notification:", post)


# Execution
def main():

    # Create department
    department = Department()

    # Create students
    ahmed = Student("Ahmed")
    salem = Student("Salem")
    fatima = Student("Fatima")

    # Students register
    department.attach(ahmed)
    department.attach(salem)
    department.attach(fatima)

    # Publish a new post
    department.publish_post("Exam Schedule")

    # Salem unsubscribes
    department.detach(salem)

    # Publish another post
    department.publish_post("New Course")


if __name__ == "__main__":
    main()