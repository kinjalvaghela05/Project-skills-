class Person:
    def __init__(self, name: str = "Unknown", age: int = 0):
        self.name = name
        self.age = age

    def display(self):
        print(f"Name: {self.name}, Age: {self.age}")

    def __del__(self):
        pass


class Employee(Person):
    def __init__(self, name: str = "Unknown", age: int = 0, employee_id: str = "N/A", salary: float = 0.0):
      
        self.__employee_id = employee_id
        self.__salary = float(salary)

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            name=data.get("name", "Unknown"),
            age=data.get("age", 0),
            employee_id=data.get("employee_id", "N/A"),
            salary=data.get("salary", 0.0),
        )

   
    def get_employee_id(self):
        return self.__employee_id

    def set_employee_id(self, employee_id: str):
        if employee_id and employee_id.strip():
            self.__employee_id = employee_id.strip()
        else:
            print("Invalid Employee ID. Keeping existing value.")

   
    def get_salary(self):
        return self.__salary

    def set_salary(self, salary: float):
        if salary >= 0:
            self.__salary = float(salary)
        else:
            print("Salary cannot be negative. Keeping existing value.")

    def display(self):
        super().display()
        print(f"Employee ID: {self.__employee_id}, Salary: ₹{self.__salary:.2f}")

    def __del__(self):
        pass


class Manager(Employee):
    def __init__(self, name: str, age: int, employee_id: str, salary: float, department: str):
        super().__init__(name, age, employee_id, salary)
        self.department = department

    def display(self):
        super().display()
        print(f"Department: {self.department}")


class Developer(Employee):
    def __init__(self, name: str, age: int, employee_id: str, salary: float, programming_language: str):
        super().__init__(name, age, employee_id, salary)
        self.programming_language = programming_language

    def display(self):
        super().display()
        print(f"Programming Language: {self.programming_language}")


def check_subclass_relationships():
    print("\n--- Subclass Verification ---")
    print("Is Employee a subclass of Person?", issubclass(Employee, Person))
    print("Is Manager a subclass of Employee?", issubclass(Manager, Employee))
    print("Is Developer a subclass of Employee?", issubclass(Developer, Employee))
    print("Is Person a subclass of Employee?", issubclass(Person, Employee))


def main():
    records = []
    print("--- Python OOP Project: Employee Management System ---")

    while True:
        print("\nChoose an operation:")
        print("1. Create a Person")
        print("2. Create an Employee")
        print("3. Create a Manager")
        print("4. Create a Developer")
        print("5. Show Details")
        print("6. Check Subclass Relationships (issubclass)")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            name = input("Enter Name: ").strip()
            age = int(input("Enter Age: ").strip())
            person = Person(name, age)
            records.append(person)
            print(f"Person created with name: {person.name} and age: {person.age}.")

        elif choice == "2":
            name = input("Enter Name: ").strip()
            age = int(input("Enter Age: ").strip())
            emp_id = input("Enter Employee ID: ").strip()
            salary = float(input("Enter Salary: ").strip())
            emp = Employee(name, age, emp_id, salary)
            records.append(emp)
            print(
                f"Employee created with name: {emp.name}, age: {emp.age}, "
                f"ID: {emp.get_employee_id()}, and salary: ₹{emp.get_salary():.2f}."
            )

        elif choice == "3":
            name = input("Enter Name: ").strip()
            age = int(input("Enter Age: ").strip())
            emp_id = input("Enter Employee ID: ").strip()
            salary = float(input("Enter Salary: ").strip())
            department = input("Enter Department: ").strip()
            mgr = Manager(name, age, emp_id, salary, department)
            records.append(mgr)
            print(
                f"Manager created with name: {mgr.name}, age: {mgr.age}, "
                f"ID: {mgr.get_employee_id()}, salary: ₹{mgr.get_salary():.2f}, "
                f"and department: {mgr.department}."
            )

        elif choice == "4":
            name = input("Enter Name: ").strip()
            age = int(input("Enter Age: ").strip())
            emp_id = input("Enter Employee ID: ").strip()
            salary = float(input("Enter Salary: ").strip())
            language = input("Enter Programming Language: ").strip()
            dev = Developer(name, age, emp_id, salary, language)
            records.append(dev)
            print(
                f"Developer created with name: {dev.name}, age: {dev.age}, "
                f"ID: {dev.get_employee_id()}, salary: ₹{dev.get_salary():.2f}, "
                f"and language: {dev.programming_language}."
            )

        elif choice == "5":
            print("\nChoose details to show:")
            print("1. All Records")
            print("2. Person only")
            print("3. Employee only")
            print("4. Manager only")
            print("5. Developer only")
            sub_choice = input("Enter your choice: ").strip()

            if sub_choice == "1":
                for item in records:
                    print("-" * 30)
                    item.display()
            elif sub_choice == "2":
                for item in records:
                    if type(item) is Person:
                        print("-" * 30)
                        item.display()
            elif sub_choice == "3":
                for item in records:
                    if type(item) is Employee:
                        print("-" * 30)
                        item.display()
            elif sub_choice == "4":
                for item in records:
                    if isinstance(item, Manager):
                        print("-" * 30)
                        item.display()
            elif sub_choice == "5":
                for item in records:
                    if isinstance(item, Developer):
                        print("-" * 30)
                        item.display()
            else:
                print("Invalid filter option.")

        elif choice == "6":
            check_subclass_relationships()

        elif choice == "7":
            records.clear()
            print("Exiting the system. All resources have been freed.")
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()
