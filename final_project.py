
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_csv("titanic.csv")


while True:


    print("   TITANIC SURVIVAL ANALYSIS")
    print("================================")

    print("1. Show Dataset")
    print("2. Survival Analysis")
    print("3. Gender Analysis")
    print("4. Passenger Class Analysis")
    print("5. Age Analysis")
    print("6. Show Graphs")
    print("7. Exit")

    print("================================")

    choice = input("Enter your choice: ")

   
    if choice == "1":

        print("\nFirst 5 Records")
        print(df.head())

        print("\nDataset Information")
        print("Total Passengers:", len(df))

    
    elif choice == "2":

        print("\nSurvival Analysis")

        survived = df["Survived"].value_counts()

        print("Not Survived:", survived.get(0, 0))
        print("Survived:", survived.get(1, 0))

        rate = df["Survived"].mean() * 100

        print("Survival Rate:", round(rate, 2), "%")

    
    elif choice == "3":

        print("\nGender Analysis")

        gender = df.groupby("Sex")["Survived"].mean() * 100

        print(gender)

        gender.plot(kind="bar")

        plt.title("Survival Rate by Gender")
        plt.xlabel("Gender")
        plt.ylabel("Survival Rate (%)")
        plt.show()

    
    elif choice == "4":

        print("\nPassenger Class Analysis")

        passenger = df.groupby("Pclass")["Survived"].mean() * 100

        print(passenger)

        passenger.plot(kind="bar")

        plt.title("Survival Rate by Passenger Class")
        plt.xlabel("Passenger Class")
        plt.ylabel("Survival Rate (%)")
        plt.show()

   
    elif choice == "5":

        print("\nAge Analysis")

        print("Average Age:", round(df["Age"].mean(), 2))

        sns.histplot(df["Age"].dropna())
        plt.ylim(0,15)
        plt.title("Passenger Age Analysis")
        plt.xlabel("Age")
        plt.ylabel("Number of Passengers")
        plt.show()

    
    elif choice == "6":

        print("\nShowing Survival Graph")

        sns.countplot(data=df, x="Survived")

        plt.title("Titanic Survival Count")
        plt.xlabel("Survived (0 = No, 1 = Yes)")
        plt.ylabel("Number of Passengers")
        plt.show()

   
    elif choice == "7":

        print("\nThank You!")
        print("Project Completed Successfully")

        break

    else:

        print("\nInvalid Choice! Please Try Again.")
