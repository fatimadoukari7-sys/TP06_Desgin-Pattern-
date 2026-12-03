
class RealSubject:

    def request(self):
        print("Access granted! Welcome to the stadium.")


class Proxy:

    def __init__(self, real_subject, health_pass):
        self._real_subject = real_subject
        self.health_pass = health_pass

    def request(self):

        print("Proxy: Checking health pass...")

        if self.health_pass:
            print("Health pass is valid.")
            self._real_subject.request()
        else:
            print("Access denied! Invalid health pass.")


def client_code(subject):
    subject.request()


if __name__ == "__main__":

    real_subject = RealSubject()

    print("Person 1:")
    proxy1 = Proxy(real_subject, True)
    client_code(proxy1)

    print("\nPerson 2:")
    proxy2 = Proxy(real_subject, False)
    client_code(proxy2)