
print("\nWelcome to Data Analyzer and Transformer Program.")
print("-" * 49)

data = []

while True:

    print("""
Main Menu:
1. Input Data
2. Display Data Summary (Built-in Functions)
3. Calculate Factorial (Recursion)
4. Filter Data by Threshold (Lambda Function)
5. Sort Data
6. Display Dataset (User Defined Functions)
7. Exit Program
""")

    try:
        choice = int(input("Please Enter your choice: "))

    except ValueError:
        print("Invalid input! Please enter a number.")
        continue

    # OPTION 1: INPUT DATA
    if choice == 1:

        a = input("\nEnter data for a 1D array (separated by spaces): ")

        try:
            b = a.split()
            data = [int(x) for x in b]

            if not data:
                print("Please enter at least one number!")
            else:
                print("\nData has been stored successfully!")
                print("Dataset:", data)

        except ValueError:
            print("Please enter only integer values!")

    # OPTION 2: DATA SUMMARY USING BUILT-IN FUNCTIONS
    elif choice == 2:

        if not data:
            print("\nPlease enter data first!")

        else:
            print("\nData Summary:")

            print("- Total elements:", len(data))
            print("- Minimum value:", min(data))
            print("- Maximum value:", max(data))
            print("- Sum of all values:", sum(data))

            ave = sum(data) / len(data)

            print("- Average value:", ave)

    # OPTION 3: FACTORIAL USING RECURSION
    elif choice == 3:

        try:
            n = int(input("\nEnter a number to calculate its factorial: "))

            def fact(n):
                """
                This function finds the factorial
                of a given number.
                """

                if n < 0:
                    return "Factorial is not possible for negative numbers."

                elif n == 0 or n == 1:
                    return 1

                else:
                    return n * fact(n - 1)

            print(f"\nFactorial of {n} is: {fact(n)}")
            print("\nFunction Documentation:")
            print(fact.__doc__)

        except ValueError:
            print("Please enter a valid integer!")

    # OPTION 4: FILTER DATA USING LAMBDA
    elif choice == 4:

        if not data:
            print("\nPlease enter data first!")

        else:
            try:
                f = int(input("\nEnter a threshold value: "))

                filt = list(filter(lambda m: m >= f, data))

                print(f"\nFiltered Data (value >= {f}): {filt}")

            except ValueError:
                print("Please enter a valid threshold!")

    # OPTION 5: SORT DATA
    elif choice == 5:

        if not data:
            print("\nPlease enter data first!")

        else:
            print("\nChoose Sorting Option:")
            print("1. Ascending")
            print("2. Descending")

            try:
                m = int(input("\nEnter your choice: "))

                if m == 1:
                    asc = sorted(data)
                    print("\nSorted Data in Ascending Order:")
                    print(asc)

                elif m == 2:
                    dsc = sorted(data, reverse=True)
                    print("\nSorted Data in Descending Order:")
                    print(dsc)

                else:
                    print("Invalid sorting option!")

            except ValueError:
                print("Please enter a valid option!")

    # OPTION 6: STATISTICS USING USER-DEFINED FUNCTIONS
    elif choice == 6:

        if not data:
            print("\nPlease enter data first!")

        else:
            print("\nDataset Statistics:")

            # Minimum Function
            def mi():
                """
                Finds minimum value from dataset.
                """

                mini = data[0]

                for x in data:
                    if x < mini:
                        mini = x

                print("- Minimum value:", mini)

            # Maximum Function
            def mx():
                """
                Finds maximum value from dataset.
                """

                maxi = data[0]

                for x in data:
                    if x > maxi:
                        maxi = x

                print("- Maximum value:", maxi)

            # Sum Function
            def calculate_sum():
                """
                Calculates sum of all dataset values.
                """

                s = 0

                for x in data:
                    s += x

                print("- Sum of all values:", s)

                return s

            # Average Function
            def ave():
                """
                Calculates average of dataset values.
                """

                c = 0

                for x in data:
                    c += 1

                s = calculate_sum()

                a = s / c

                print("- Average value:", a)

            # Calling Functions
            mi()
            mx()
            ave()

            print("\nFunction Documentation:")
            print(mi.__doc__)
            print(mx.__doc__)
            print(calculate_sum.__doc__)
            print(ave.__doc__)

    # OPTION 7: EXIT PROGRAM
    elif choice == 7:

        print("\nThank you for using the Data Analyzer and Transformer Program.")
        print("Goodbye!")
        print("-" * 62)

        break

    # INVALID OPTION
    else:
        print("\nInvalid Option! Please select between 1 and 7.")
