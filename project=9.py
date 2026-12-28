
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


class SalesDataAnalyzer:

    def __init__(self):
        self.data = None
        self.fig = None


    def load_data(self, fn):
        self.data = pd.read_csv(fn)
        print("Dataset Loaded Successfully!")
        print(self.data)


    def explore_data(self):
        if self.data is None:
            print("Load Dataset First")
            return

        print("\nFirst 5 Rows")
        print(self.data.head())

        print("\nLast 5 Rows")
        print(self.data.tail())

        print("\nDataset Information")
        self.data.info()

        print("\nDataset Description")
        print(self.data.describe())

        print("\nColumn Names")
        print(self.data.columns)


    def clean_data(self):
        if self.data is None:
            print("Load Dataset First")
            return

        print(self.data.isnull().sum())

        print("1. Remove Missing Values")
        print("2. Fill Missing Values")

        ch = input("Enter Choice: ")

        if ch == '1':
            self.data = self.data.dropna()
            print("Missing Values Removed")

        elif ch == '2':
            self.data = self.data.fillna(0)
            print("Missing Values Filled")

        else:
            print("Wrong Choice")

   
    def mathematical_operations(self):
        if self.data is None:
            print("Load Dataset First")
            return

        df = self.data.select_dtypes(include='number')
        arr = df.to_numpy()

        print("Addition")
        print(arr + 10)

        print("Subtraction")
        print(arr - 10)

        print("Multiplication")
        print(arr * 2)

        print("Division")
        print(arr / 2)

        print("Indexing")
        print(arr[0])

        print("Slicing")
        print(arr[0:3])

        print("Combining")
        print(np.concatenate((arr, arr)))

        print("Splitting")
        print(np.array_split(arr, 2))

    
    def combine_data(self, oth_df):
        df = pd.concat([self.data, oth_df])
        print("Combined Data")
        print(df)

    
    def split_data(self):
        if self.data is None:
            print("Load Dataset First")
            return

        col = input("Enter Column Name: ")
        val = input("Enter Value: ")

        if col in self.data.columns:
            df1 = self.data[self.data[col] == val]
            df2 = self.data[self.data[col] != val]

            print("First Data")
            print(df1)

            print("Second Data")
            print(df2)
        else:
            print("Column Not Found")

   
    def search_sort_filter(self):
        if self.data is None:
            print("Load Dataset First")
            return

        print("1. Search")
        print("2. Sort")
        print("3. Filter")

        ch = input("Enter Choice: ")
        col = input("Enter Column Name: ")

        if col not in self.data.columns:
            print("Column Not Found")
            return

        if ch == '1':
            val = input("Enter Value: ")
            print(self.data[self.data[col].astype(str) == val])

        elif ch == '2':
            print(self.data.sort_values(by=col))

        elif ch == '3':
            val = float(input("Enter Number: "))
            print(self.data[self.data[col] > val])

        else:
            print("Wrong Choice")

    
    def aggregate_functions(self):
        if self.data is None:
            print("Load Dataset First")
            return

        df = self.data.select_dtypes(include='number')

        print("Sum")
        print(df.sum())

        print("Mean")
        print(df.mean())

        print("Maximum")
        print(df.max())

        print("Minimum")
        print(df.min())

    
    def statistical_analysis(self):
        if self.data is None:
            print("Load Dataset First")
            return

        df = self.data.select_dtypes(include='number')

        print("Mean")
        print(df.mean())

        print("Median")
        print(df.median())

        print("Mode")
        print(df.mode())

        print("Standard Deviation")
        print(df.std())

        print("Variance")
        print(df.var())

    
    def create_pivot_table(self):
        if self.data is None:
            print("Load Dataset First")
            return

        pt = pd.pivot_table(
            self.data,
            values='Sales',
            index='Region',
            columns='Product',
            aggfunc='sum',
            fill_value=0
        )

        print(pt)

   
    def visualize_data(self):
        if self.data is None:
            print("Load Dataset First")
            return

        print("1. Bar Plot")
        print("2. Line Plot")
        print("3. Pie Chart")
        print("4. Scatter Plot")
        print("5. Histogram")
        print("6. Seaborn Plot")

        ch = input("Enter Choice: ")

        if ch == '1':
            df = self.data.groupby('Product')['Sales'].sum()
            df.plot(kind='bar')

        elif ch == '2':
            plt.plot(self.data['Date'], self.data['Sales'])

        elif ch == '3':
            df = self.data.groupby('Product')['Sales'].sum()
            df.plot(kind='pie', autopct='%1.1f%%')

        elif ch == '4':
            plt.scatter(self.data['Sales'], self.data['Profit'])

        elif ch == '5':
            plt.hist(self.data['Sales'])

        elif ch == '6':
            sns.barplot(data=self.data, x='Product', y='Sales')

        else:
            print("Wrong Choice")
            return

        plt.title("Sales Data Visualization")
        plt.tight_layout()

        self.fig = plt.gcf()
        plt.show()

   
    def save_visualization(self):
        if self.fig is None:
            print("Create Graph First")
            return

        fn = input("Enter File Name: ")
        self.fig.savefig(fn)
        print("Graph Saved Successfully!")


ob = SalesDataAnalyzer()

while True:

   
    print(" PANDAS ANALYZER & VISUALIZATION")
   

    print("1. Load Dataset")
    print("2. Explore Data")
    print("3. Clean Data")
    print("4. Mathematical Operations")
    print("5. Combine Data")
    print("6. Split Data")
    print("7. Search Sort Filter")
    print("8. Aggregate Functions")
    print("9. Statistical Analysis")
    print("10. Pivot Table")
    print("11. Data Visualization")
    print("12. Save Visualization")
    print("13. Exit")

    ch = input("\nEnter Your Choice: ")

    if ch == '1':
        fn = input("Enter CSV File Name: ")
        ob.load_data(fn)

    elif ch == '2':
        ob.explore_data()

    elif ch == '3':
        ob.clean_data()

    elif ch == '4':
        ob.mathematical_operations()

    elif ch == '5':
        fn = input("Enter Second CSV File: ")
        oth_df = pd.read_csv(fn)
        ob.combine_data(oth_df)

    elif ch == '6':
        ob.split_data()

    elif ch == '7':
        ob.search_sort_filter()

    elif ch == '8':
        ob.aggregate_functions()

    elif ch == '9':
        ob.statistical_analysis()

    elif ch == '10':
        ob.create_pivot_table()

    elif ch == '11':
        ob.visualize_data()

    elif ch == '12':
        ob.save_visualization()

    elif ch == '13':
        print("Thank You! Program Closed.")
        break

    else:
        print("Invalid Choice!")
