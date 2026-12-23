import matplotlib.pyplot as plt
import pandas as pd

data = None
chart = None

while True:
    print("\n========== Data Analysis & Visualization Program ==========")
    print("Please select an option:")
    print("1. Load Dataset")
    print("2. Explore Data")
    print("3. Perform DataFrame Operations")
    print("4. Handle Missing Data")
    print("5. Generate Descriptive Statistics")
    print("6. Data Visualization")
    print("7. Save Visualization")
    print("8. Exit")
    print("============================================================")

    ch = input("\nEnter your choice: ")

    if ch == "1":
        print("\n== Load Dataset ==")
        file_name = input("Enter the path of the dataset (CSV file): ")
        data = pd.read_csv(file_name)
        print("Dataset loaded successfully!")

    elif ch == "2":
        print("\n== Explore Data ==")
        print("1. Display the first 5 rows")
        print("2. Display the last 5 rows")
        print("3. Display column names")
        print("4. Display data types")
        print("5. Display basic info")
        c2 = input("Enter your choice: ")
        print()

        if c2 == "1":
            print(data.head())
        elif c2 == "2":
            print(data.tail())
        elif c2 == "3":
            print(data.columns)
        elif c2 == "4":
            print(data.dtypes)
        elif c2 == "5":
            data.info()

    elif ch == "3":
        print("\n== Perform DataFrame Operations ==")
        print("1. Sort values")
        print("2. Filter rows")
        c3 = input("Enter your choice: ")

        if c3 == "1":
            col = input("Enter column name: ")
            print(data.sort_values(by=col))
        elif c3 == "2":
            col = input("Enter column name: ")
            val = input("Enter value: ")
            print(data[data[col].astype(str) == val])

    elif ch == "4":
        print("\n== Handle Missing Data ==")
        print("1. Display rows with missing values")
        print("2. Fill missing values with mean")
        print("3. Drop rows with missing values")
        print("4. Replace missing values with a specific value")
        c4 = input("Enter your choice: ")

        if c4 == "1":
            m = data[data.isnull().any(axis=1)]
            if len(m) == 0:
                print("\nNo missing values found in the dataset!")
            else:
                print(m)
        elif c4 == "2":
            data = data.fillna(data.mean(numeric_only=True))
            print("Missing values filled with mean!")
        elif c4 == "3":
            data = data.dropna()
            print("Rows with missing values dropped!")
        elif c4 == "4":
            v = input("Enter specific value: ")
            data = data.fillna(v)
            print("Missing values replaced!")

    elif ch == "5":
        print("\n== Generate Descriptive Statistics ==")
        print(data.describe())

    elif ch == "6":
        print("\n== Data Visualization ==")
        print("1. Bar Plot")
        print("2. Line Plot")
        print("3. Scatter Plot")
        print("4. Pie Chart")
        print("5. Histogram")
        print("6. Stack Plot")
        c6 = input("Enter your choice: ")

        if c6 == "1":
            print("\n== Bar Plot ==")
            x = input("Enter x-axis column name: ")
            y = input("Enter y-axis column name: ")
            print("Generating bar plot...")
            chart = plt.figure()
            plt.bar(data[x], data[y])
            plt.xlabel(x)
            plt.ylabel(y)
            plt.show()
            print("Bar plot displayed successfully!")

        elif c6 == "2":
            print("\n== Line Plot ==")
            x = input("Enter x-axis column name: ")
            y = input("Enter y-axis column name: ")
            print("Generating line plot...")
            chart = plt.figure()
            plt.plot(data[x], data[y])
            plt.xlabel(x)
            plt.ylabel(y)
            plt.show()
            print("Line plot displayed successfully!")

        elif c6 == "3":
            print("\n== Scatter Plot ==")
            x = input("Enter x-axis column name: ")
            y = input("Enter y-axis column name: ")
            print("Generating scatter plot...")
            chart = plt.figure()
            plt.scatter(data[x], data[y])
            plt.xlabel(x)
            plt.ylabel(y)
            plt.show()
            print("Scatter plot displayed successfully!")

        elif c6 == "4":
            print("\n== Pie Chart ==")
            l = input("Enter labels column name: ")
            v = input("Enter values column name: ")
            print("Generating pie chart...")
            chart = plt.figure()
            plt.pie(data[v], labels=data[l], autopct="%1.1f%%")
            plt.show()
            print("Pie chart displayed successfully!")

        elif c6 == "5":
            print("\n== Histogram ==")
            col = input("Enter column name: ")
            print("Generating histogram...")
            chart = plt.figure()
            plt.hist(data[col])
            plt.xlabel(col)
            plt.show()
            print("Histogram displayed successfully!")

        elif c6 == "6":
            print("\n== Stack Plot ==")
            x = input("Enter x-axis column name: ")
            y1 = input("Enter first y-axis column name: ")
            y2 = input("Enter second y-axis column name: ")
            print("Generating stack plot...")
            chart = plt.figure()
            plt.stackplot(data[x], data[y1], data[y2], labels=[y1, y2])
            plt.legend()
            plt.show()
            print("Stack plot displayed successfully!")

    elif ch == "7":
        print("\n== Save Visualization ==")
        fname = input(
            "Enter file name to save the plot (e.g., scatter_plot.png): "
        )
        chart.savefig(fname)
        print(f"Visualization saved as {fname} successfully!")

    elif ch == "8":
        print("\nExiting the program. Goodbye!")
        break
