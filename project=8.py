import numpy as np

def show_menu():
    print("\nWelcome to the NumPy Analyzer!")
    print("---------------------------------")
    print("1. Create a Numpy Array")
    print("2. Perform Mathematical Operations")
    print("3. Combine or Split Arrays")
    print("4. Search, Sort, or Filter Arrays")
    print("5. Compute Aggregates and Statistics")
    print("6. Exit")



class DataAnalytics:
    total_arrays = 0

    def __init__(self, arr=None):
        self.__arr = arr
        DataAnalytics.total_arrays += 1

    @classmethod
    def get_total_arrays(cls):
        return cls.total_arrays

    @staticmethod
    def same_shape(a, b):
        return a.shape == b.shape

    def __has_array(self):
        if self.__arr is None:
            print("Pehle option 1 se array banao!")
            return False
        return True

    def create_array(self):
        choice = int(input("1. 1D Array  2. 2D Array  3. 3D Array\nChoice: "))
        if choice == 1:
            n = int(input("Kitne elements: "))
            vals = list(map(float, input("Elements (space se): ").split()))
            self.__arr = np.array(vals)
        elif choice == 2:
            r = int(input("Rows: "))
            c = int(input("Columns: "))
            vals = list(map(float, input(f"{r*c} elements (space se): ").split()))
            self.__arr = np.array(vals).reshape(r, c)
        elif choice == 3:
            d = int(input("Depth: "))
            r = int(input("Rows: "))
            c = int(input("Columns: "))
            vals = list(map(float, input(f"{d*r*c} elements (space se): ").split()))
            self.__arr = np.array(vals).reshape(d, r, c)
        else:
            print("Galat choice")
            return

        print("Array ban gaya:\n", self.__arr)

        while True:
            op = int(input("1. Indexing  2. Slicing  3. Back\nChoice: "))
            if op == 1:
                dims = len(self.__arr.shape)
                if dims == 1:
                    i = int(input("Index: "))
                    print("Value:", self.__arr[i])
                elif dims == 2:
                    r = int(input("Row: "))
                    c = int(input("Col: "))
                    print("Value:", self.__arr[r, c])
                else:
                    d = int(input("Depth: "))
                    r = int(input("Row: "))
                    c = int(input("Col: "))
                    print("Value:", self.__arr[d, r, c])
            elif op == 2:
                if len(self.__arr.shape) == 2:
                    r1, r2 = map(int, input("Row start:end: ").split(":"))
                    c1, c2 = map(int, input("Col start:end: ").split(":"))
                    print(self.__arr[r1:r2, c1:c2])
                else:
                    s1, s2 = map(int, input("Start:end: ").split(":"))
                    print(self.__arr[s1:s2])
            else:
                break

    def math_operations(self):
        if not self.__has_array():
            return

        a = self.__arr
        print("\n1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Dot Product & Matrix Multiplication (2D)")
        op = int(input("Enter choice: "))

        if op in (1, 2, 3, 4):
            print("Original Array:\n", a)
            vals = list(map(float, input(f"Enter {a.size} elements: ").split()))
            if len(vals) != a.size:
                print(f"Exact {a.size} elements daalo.")
                return

            b = np.array(vals).reshape(a.shape)
            if not self.same_shape(a, b):
                print("Shape match nahi hua.")
                return

            print("Second Array:\n", b)
            if op == 1:
                print("Result of Addition:\n", a + b)
            elif op == 2:
                print("Result of Subtraction:\n", a - b)
            elif op == 3:
                print("Result of Multiplication:\n", a * b)
            elif op == 4:
                if np.any(b == 0):
                    print("Zero se divide nahi kar sakte.")
                    return
                print("Result of Division:\n", a / b)

        elif op == 5:
            if len(a.shape) != 2:
                print("Dot/Matrix multi.")
                return

            r2 = int(input("Second matrix rows: "))
            c2 = int(input("Second matrix cols: "))
            vals = list(map(float, input(f"Enter {r2 * c2} elements: ").split()))
            if len(vals) != r2 * c2:
                print(f" Enter perfect elements .")
                return

            b = np.array(vals).reshape(r2, c2)
            print("Original Array:\n", a)
            print("Second Array:\n", b)

            if a.shape == b.shape:
                print("Dot Product:\n", np.dot(a, b))
            else:
                print("For dot product matrix are must be same.")

            if a.shape[1] == b.shape[0]:
                print("Matrix Multiplication:\n", a @ b)
            else:
                print("Matrix multiplication ke liye rows/cols match nahi hue.")
        else:
            print("Galat choice.")

    def combine_or_split(self):
        if not self.__has_array():
            return
        a = self.__arr
        op = int(input("1. Combine (vstack)  2. Split\nChoice: "))
        if op == 1:
            vals = list(map(float, input(f"{a.size} elements: ").split()))
            b = np.array(vals).reshape(a.shape)
            print("Combined Array:\n", np.vstack((a, b)))
        elif op == 2:
            parts = int(input("Kitne parts mein split karna hai: "))
            axis = int(input("Axis (0 ya 1): ")) if len(a.shape) > 1 else 0
            print("Split Arrays:\n", np.array_split(a, parts, axis=axis))

    def search_sort_filter(self):
        if not self.__has_array():
            return
        a = self.__arr
        op = int(input("1. Search  2. Sort  3. Filter\nChoice: "))
        if op == 1:
            val = float(input("Kaunsi value dhoondhni hai: "))
            print("Positions:", np.where(a == val))
        elif op == 2:
            order = input("asc ya desc: ").strip().lower()
            sorted_arr = np.sort(a, axis=-1)
            if order == "desc":
                sorted_arr = sorted_arr[..., ::-1]
            print("Sorted Array:\n", sorted_arr)
        elif op == 3:
            cond = input("Condition likho (jaise x > 20): ")
            x = a
            print("Filtered:\n", a[eval(cond)])

    def stats(self):
        if not self.__has_array():
            return
        a = self.__arr
        op = int(input("1. Sum  2. Mean  3. Median  4. Std  5. Var  6. Min/Max/Percentile/Corr\nChoice: "))
        if op == 1:
            print("Sum:", np.sum(a))
        elif op == 2:
            print("Mean:", np.mean(a))
        elif op == 3:
            print("Median:", np.median(a))
        elif op == 4:
            print("Std Dev:", np.std(a))
        elif op == 5:
            print("Variance:", np.var(a))
        elif op == 6:
            p = float(input("Percentile (0-100): "))
            print("Min:", np.min(a), "Max:", np.max(a), "Percentile:", np.percentile(a, p))
            if len(a.shape) == 2 and a.shape[0] > 1:
                print("Correlation:\n", np.corrcoef(a))



analyzer = DataAnalytics()

while True:
    show_menu()
    ch = int(input("Enter your choice: "))
    if ch == 1:
        analyzer.create_array()
    elif ch == 2:
        analyzer.math_operations()
    elif ch == 3:
        analyzer.combine_or_split()
    elif ch == 4:
        analyzer.search_sort_filter()
    elif ch == 5:
        analyzer.stats()
    elif ch == 6:
        print("Thank you for using the NumPy Analyzer!\nGoodbye!")
        break
    else:
        print("1 se 6 ke beech number daalo.")
