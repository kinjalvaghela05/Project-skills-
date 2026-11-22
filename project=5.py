
class Item:
    def __init__(self, title="Untitled", year=2026):
        self.title = title
        self.year = year

    def show_info(self):
        print("Title:", self.title)
        print("Year:", self.year)



class DigitalMedia:
    def __init__(self, platform="Library ", duration_mins=0):
        self.platform = platform
        self.duration_mins = int(duration_mins)

    def show_media_info(self):
        print("Platform:", self.platform)
        print("Duration (mins):", self.duration_mins)



class Book(Item):
    def __init__(self, title="Untitled", year=2026, book_id="B0", price=0.0):
        super().__init__(title, year)
        self.__book_id = book_id      
        self.__price = float(price)    

    def get_book_id(self):
        return self.__book_id

    def set_book_id(self, new_id):
        if new_id != "":
            self.__book_id = new_id
        else:
            print("Book ID cannot be empty.")

    def get_price(self):
        return self.__price

    def set_price(self, new_price):
        if new_price >= 0:
            self.__price = float(new_price)
        else:
            print("Price cannot be negative.")

    @classmethod
    def quick_book(cls, title, book_id):
        return cls(title, 2026, book_id, 100.0)

    def show_info(self):
        print("Book Title:", self.title)
        print("Year:", self.year)
        print("Book ID:", self.__book_id)
        print("Price:", self.__price)

    def __del__(self):
        pass



class Magazine(Book):
    def __init__(self, title="Untitled", year=2026, book_id="M0", price=0.0, issue="Monthly"):
        super().__init__(title, year, book_id, price)
        self.issue = issue

    def show_info(self):
        print("Magazine Title:", self.title)
        print("Year:", self.year)
        print("ID:", self.get_book_id())
        print("Price:", self.get_price())
        print("Issue:", self.issue)



class EBook(Book):
    def __init__(self, title="Untitled", year=2026, book_id="EB0", price=0.0, file_format="PDF"):
        super().__init__(title, year, book_id, price)
        self.file_format = file_format

    def show_info(self):
        print("EBook Title:", self.title)
        print("Year:", self.year)
        print("ID:", self.get_book_id())
        print("Price:", self.get_price())
        print("Format:", self.file_format)



class AudioBook(DigitalMedia):
    def __init__(self, title="Untitled", platform="Library ", duration_mins=30, narrator="Narrator"):
        super().__init__(platform, duration_mins)
        self.title = title
        self.narrator = narrator

    def show_info(self):
        print("AudioBook Title:", self.title)
        print("Narrator:", self.narrator)
        self.show_media_info()


def main():
    items = []
    books = []
    magazines = []
    ebooks = []
    audiobooks = []

    print("=== Library OOP Project ===")
    print("Is Magazine a subclass of Book?", issubclass(Magazine, Book))
    print("Is EBook a subclass of Book?", issubclass(EBook, Book))
    print("Is AudioBook a subclass of DigitalMedia?", issubclass(AudioBook, DigitalMedia))

    while True:
        print("\n1. Add Item")
        print("2. Add Book")
        print("3. Add Magazine")
        print("4. Add EBook")
        print("5. Add AudioBook")
        print("6. Show All Records")
        print("7. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            title = input("Enter title: ")
            year = int(input("Enter year: "))
            items.append(Item(title, year))
            print("Item added!")
            print("\n--choose another option.--")

        elif choice == "2":
            title = input("Enter book title: ")
            year = int(input("Enter year: "))
            book_id = input("Enter book ID: ")
            price = float(input("Enter price: "))
            books.append(Book(title, year, book_id, price))
            print("Book added!")
            print("\n--choose another option.--")


        elif choice == "3":
            title = input("Enter magazine title: ")
            year = int(input("Enter year: "))
            book_id = input("Enter magazine ID: ")
            price = float(input("Enter price: "))
            issue = input("Enter issue (Weekly/Monthly): ")
            magazines.append(Magazine(title, year, book_id, price, issue))
            print("Magazine added!")
            print("\n--choose another option.--")


        elif choice == "4":
            title = input("Enter ebook title: ")
            year = int(input("Enter year: "))
            book_id = input("Enter ebook ID: ")
            price = float(input("Enter price: "))
            fmt = input("Enter format (PDF/EPUB): ")
            ebooks.append(EBook(title, year, book_id, price, fmt))
            print("EBook added!")
            print("\n--choose another option.--")


        elif choice == "5":
            title = input("Enter audiobook title: ")
            platform = input("Enter platform: ")
            duration = int(input("Enter duration in minutes: "))
            narrator = input("Enter narrator name: ")
            audiobooks.append(AudioBook(title, platform, duration, narrator))
            print("AudioBook added!")
            print("\n--choose another option.--")


        elif choice == "6":
            print("\n--- Items ---")
            for x in items:
                x.show_info()
                print("-" * 20)

            print("--- Books ---")
            for x in books:
                x.show_info()
                print("-" * 20)

            print("--- Magazines ---")
            for x in magazines:
                x.show_info()
                print("-" * 20)

            print("--- EBooks ---")
            for x in ebooks:
                x.show_info()
                print("-" * 20)

            print("--- AudioBooks ---")
            for x in audiobooks:
                x.show_info()
                print("-" * 20)

        elif choice == "7":
            items.clear()
            books.clear()
            magazines.clear()
            ebooks.clear()
            audiobooks.clear()
            print("Exiting program. Bye!")
            break

        else:
            print("Wrong choice. Try again.")


if __name__ == "__main__":
    main()
