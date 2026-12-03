# Subject
class Calendar:

    def __init__(self):
        self.users = []

    # Register a user
    def attach(self, user):
        self.users.append(user)

    # Unregister a user
    def detach(self, user):
        self.users.remove(user)

    # Notify all users
    def notify(self, reminder):
        for user in self.users:
            user.update(reminder)

    # Add a new reminder
    def add_reminder(self, reminder):
        print("\nNew Reminder:", reminder)
        self.notify(reminder)


# Observer
class User:

    def __init__(self, name):
        self.name = name

    # Receive reminder
    def update(self, reminder):
        print(self.name, "received reminder:", reminder)


# Execution
def main():

    # Create Calendar
    calendar = Calendar()

    # Create users
    ahmed = User("Ahmed")
    salem = User("Salem")
    fatima = User("Fatima")

    # Users register
    calendar.attach(ahmed)
    calendar.attach(salem)
    calendar.attach(fatima)

    # Add a reminder
    calendar.add_reminder("Meeting at 10:00")

    # Salem unsubscribes
    calendar.detach(salem)

    # Add another reminder
    calendar.add_reminder("Exam tomorrow at 08:00")


if __name__ == "__main__":
    main()