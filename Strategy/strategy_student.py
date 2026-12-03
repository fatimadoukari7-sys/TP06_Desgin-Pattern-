# Student
class Student:
    def __init__(self, average, credits, units):
        self.average = average
        self.credits = credits
        self.units = units


# Strategy (Common Interface)
class Strategy:
    def check(self, student):
        pass


# Licence Strategy
class LicenceStrategy(Strategy):
    def check(self, student):
        if student.average >= 10 and student.credits >= 60 and student.units >= 10:
            return "Licence: Accepted"
        else:
            return "Licence: Rejected"


# Master Strategy
class MasterStrategy(Strategy):
    def check(self, student):
        if student.average >= 12 and student.credits >= 60 and student.units >= 10:
            return "Master: Accepted"
        else:
            return "Master: Rejected"


# Context
class Context:
    def __init__(self, strategy):
        self.strategy = strategy

    def transition(self, student):
        return self.strategy.check(student)


# Execution
def main():

    # Create a student
    student = Student(average=11, credits=60, units=10)

    print("Student Information:")
    print("Average:", student.average)
    print("Credits:", student.credits)
    print("Units:", student.units)

    # Test Licence Strategy
    print("\n--- Licence Test ---")
    context = Context(LicenceStrategy())
    print(context.transition(student))

    # Test Master Strategy
    print("\n--- Master Test ---")
    context = Context(MasterStrategy())
    print(context.transition(student))


if __name__ == "__main__":
    main()