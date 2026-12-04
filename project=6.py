import os
from datetime import datetime

def show_menu():
    print("\nWelcome to Personal Journal Manager!")
    print("Please select an option:\n")
    print("1. Add a New Entry")
    print("2. View All Entries")
    print("3. Search for an Entry")
    print("4. Delete All Entries")
    print("5. Exit")

class JournalManager:

    def __init__(self):
        self.filename = "journal.txt"

    def add_entry(self):
        text = input("Enter your journal entry: ")
        time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        try:
            f = open(self.filename, "a")
            f.write("[" + time_now + "]\n")
            f.write(text + "\n\n")
            f.close()
            print("Entry added successfully!")
        except:
            print("Error: Permission nahi hai file mein likhne ki.")

    def view_entries(self):
        try:
            f = open(self.filename, "r")
            data = f.read()
            f.close()

            if data == "":
                print("No journal entries found. Start by adding a new entry!")
            else:
                print("Your Journal Entries:")
                print("------------------------------")
                print(data)
        except:
            print("Error: The journal file does not exist. Please add a new entry first.")
        

    def search_entry(self):
        word = input("Enter a keyword or date to search: ")

        try:
            f = open(self.filename, "r")
            data = f.read()
            f.close()

            all_entries = data.split("\n\n")
            found = False

            print("Matching Entries:")
            print("------------------------------")
            for entry in all_entries:
                if word.lower() in entry.lower() and entry != "":
                    print(entry)
                    print()
                    found = True

            if found == False:
                print("No entries were found for the keyword:", word)
        except:
            print("Error: The journal file does not exist. Please add a new entry first.")

    def delete_entries(self):
        sure = input("Are you want to delete all entries? (yes/no): ")

        if sure == "yes":
            if os.path.exists(self.filename):
                try:
                    os.remove(self.filename)
                    print("All journal entries have been deleted.")
                except :
                    print("Error: Permission nahi hai file delete karne ki.")
            else:
                print("No journal entries to delete.")
        else:
            print("Delete cancelled.")


def main():
    journal = JournalManager()

    while True:
        show_menu()
        choice = input("\nUser Input: ")

        if choice == "1":
            journal.add_entry()
        elif choice == "2":
            journal.view_entries()
        elif choice == "3":
            journal.search_entry()
        elif choice == "4":
            journal.delete_entries()
        elif choice == "5":
            print("Thank you for using Personal Journal Manager. Goodbye!")
            break
        else:
            print("Invalid option. Please select a valid option from the menu.")


main()
