import datetime
def main():
    while True:
        print("\n==========================")
        print("Welcome to Multi-Utility Toolkit")
        print("==========================")
        print("1. Datetime and Time Operations")
        print("2. Mathematical Operations")
        print("3. Random Data Generation")
        print("4. Generate Unique Identifiers (UUID)")
        print("5. File Operations")
        print("6. Explore Module Attributes (dir())")
        print("7. Exit")
        ch = input("Enter your choice: ")

        if ch == "1":
            datetime_menu()
        elif ch == "2":
            math_menu()
        elif ch == "3":
            random_menu()
        elif ch == "4":
            uuid_menu()
        elif ch == "5":
            file_menu()
        elif ch == "6":
            explore_menu()
        elif ch == "7":
            print("Thank you for using the Multi-Utility Toolkit!")
            break
        else:
            print("Invalid choice")

import time
def  datetime_menu():
    while True:
        print("\n1. Show current date and time")
        print("2. Difference between two dates")
        print("3. Format date")
        print("4. Stopwatch")
        print("5.countdown Timer")
        print("6.Back to the menu:")
        ch = input("Enter your choice: ")

        if ch == "1":
            now = datetime.datetime.now()
            print("Now:", now.strftime("%Y-%m-%d %H:%M:%S"))
        elif ch == "2":
            a = input("First date (YYYY-MM-DD): ")
            b = input("Second date (YYYY-MM-DD): ")
            d1 = datetime.datetime.strptime(a, "%Y-%m-%d")
            d2 = datetime.datetime.strptime(b, "%Y-%m-%d")
            print("Difference:", abs((d2 - d1).days), "days")
        elif ch == "3":
            a = input("Date (YYYY-MM-DD): ")
            f = input("Format (example %d %B %Y): ")
            d = datetime.datetime.strptime(a, "%Y-%m-%d")
            print("Result:", d.strftime(f))
        elif ch == "4":
            input("Press Enter to start")
            s = time.time()
            input("Press Enter to stop")
            e = time.time()
            print("Time:", round(e - s, 2), "seconds")
        elif ch == "5":
            n = int(input("Seconds: "))
            while n > 0:
                print(n)
                time.sleep(1)
                n = n - 1
            print("Time's up!")
        elif ch == "6":
            break
        else:
            print("Invalid choice")
            
import math
def math_menu():
    while True:
        print("\n1. Factorial")
        print("2. Compound Interest")
        print("3. Trigonometry")
        print("4. Area of shapes")
        print("5. Back")
        ch = input("Enter your choice: ")

        if ch == "1":
            n = int(input("Enter a number: "))
            print("Factorial:", math.factorial(n))
        elif ch == "2":
            p = float(input("Principal: "))
            r = float(input("Rate (%): "))
            t = float(input("Time (years): "))
            ans = p * (1 + r / 100) ** t
            print("Compound Interest:", round(ans - p, 2))
        elif ch == "3":
            deg = float(input("Angle in degrees: "))
            rad = math.radians(deg)
            print("sin:", round(math.sin(rad), 4))
            print("cos:", round(math.cos(rad), 4))
            print("tan:", round(math.tan(rad), 4))
        elif ch == "4":
            s = input("1.Circle 2.Rectangle 3.Triangle: ")
            if s == "1":
                r = float(input("Radius: "))
                print("Area:", round(math.pi * r * r, 2))
            elif s == "2":
                l = float(input("Length: "))
                w = float(input("Width: "))
                print("Area:", l * w)
            elif s == "3":
                b = float(input("Base: "))
                h = float(input("Height: "))
                print("Area:", 0.5 * b * h)
        elif ch == "5":
            break
        else:
            print("Invalid choice")

import random      
def random_menu():
    while True:
        print("\n1. Random number")
        print("2. Random list")
        print("3. Random password")
        print("4. Random OTP")
        print("5. Back")
        ch = input("Enter your choice: ")

        if ch == "1":
            print("Number:", random.randint(1, 100))
        elif ch == "2":
            n = int(input("How many numbers: "))
            mylist = []
            for i in range(n):
                mylist.append(random.randint(1, 100))
            print("List:", mylist)
        elif ch == "3":
            n = int(input("Password length: "))
            letters = "abcABC123@#$%&"
            pwd = ""
            for i in range(n):
                pwd = pwd + random.choice(letters)
            print("Password:", pwd)
        elif ch == "4":
            otp = ""
            for i in range(6):
                otp = otp + str(random.randint(0, 9))
            print("OTP:", otp)
        elif ch == "5":
            break
        else:
            print("Invalid choice")

import uuid
def uuid_menu():
                print("\nGenerated UUID:", uuid.uuid4())
import string
def file_menu():
    while True:
        print("\n1. Create file")
        print("2. Write to file")
        print("3. Read file")
        print("4. Append to file")
        print("5. Back")
        ch = input("Enter your choice: ")

        try:
            if ch == "1":
                name = input("File name: ")
                f = open(name, "w")
                f.close()
                print("File created!")
            elif ch == "2":
                name = input("File name: ")
                text = input("Enter data: ")
                f = open(name, "w")
                f.write(text)
                f.close()
                print("Data written!")
            elif ch == "3":
                name = input("File name: ")
                f = open(name, "r")
                print("Content:", f.read())
                f.close()
            elif ch == "4":
                name = input("File name: ")
                text = input("Enter data: ")
                f = open(name, "a")
                f.write("\n" + text)
                f.close()
                print("Data added!")
            elif ch == "5":
                break
            else:
                print("Invalid choice")
        except FileNotFoundError:
            print("File not found")
def see_menu():
    print("\nExplore Module Attributes:")
    name = input("Enter module name: ")
    try:
        m = __import__(name)
        print(dir(m))
    except ImportError:
        print("Module not found!") 
            
main()
