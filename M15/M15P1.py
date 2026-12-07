class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Name:", self.name)
        print("Salary: $", format(self.salary, ",.2f"), sep="")


class Manager(Employee):
    def longTermBonus(self):
        return self.salary * 0.40

    def display(self):
        super().display()
        print("Long-term bonus: $",
              format(self.longTermBonus(), ",.2f"), sep="")


def main():
    employee1 = Employee("John", 45000)
    employee2 = Employee("Sarah", 55000)

    manager1 = Manager("Michael", 80000)
    manager2 = Manager("Emily", 100000)

    print("Employee 1")
    employee1.display()

    print("\nEmployee 2")
    employee2.display()

    print("\nManager 1")
    manager1.display()

    print("\nManager 2")
    manager2.display()


main()
