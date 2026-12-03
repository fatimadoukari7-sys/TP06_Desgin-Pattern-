
# Subsystem 1: Department Website
class DepartmentWebsite:
    def display(self):
        print("Displaying Department Website")


# Subsystem 2: Department E-learning Platform
class DepartmentElearning:
    def display(self):
        print("Displaying Department E-learning Platform")


# Subsystem 3: University E-learning Platform
class UniversityElearning:
    def display(self):
        print("Displaying University E-learning Platform")


# Subsystem 4: Facebook Pages
class FacebookPages:
    def display(self):
        print("Displaying Department, Faculty and University Facebook Pages")


# Subsystem 5: Student Groups
class StudentGroups:
    def display(self):
        print("Displaying Student Groups")


# Facade: Instead of the student interacting with each source separately, we use a Facade.
class StudentResourcesFacade:

    def __init__(self):
        # Create all subsystem objects
        self.department = DepartmentWebsite()
        self.dept_elearning = DepartmentElearning()
        self.univ_elearning = UniversityElearning()
        self.facebook = FacebookPages()
        self.groups = StudentGroups()

    # Display all resources in one place
    def display_all(self):
        self.department.display()
        self.dept_elearning.display()
        self.univ_elearning.display()
        self.facebook.display()
        self.groups.display()


# Main program
def main():

    # Create the Facade object
    facade = StudentResourcesFacade()

    # Access all resources through one method
    facade.display_all()


if __name__ == "__main__":
    main()
