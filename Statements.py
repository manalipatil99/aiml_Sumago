# MENU-DRIVEN PYTHON PRACTICAL PROGRAM

while True:

    print("\n========== MAIN MENU ==========")
    print("1. List Operations")
    print("2. Dictionary Operations")
    print("3. Break Statement")
    print("4. Continue Statement")
    print("5. Pass Statement")
    print("6. Prime Number")
    print("7. Factorial")
    print("8. Reverse a Number")
    print("9. Total Sum of Numbers")
    print("10. Sum of Digits")
    print("0. Exit")

    choice = int(input("Enter your choice: "))


    
    # 1. LIST OPERATIONS

    if choice == 1:

        numbers = [10, 20, 30, 40]

        while True:

            print("\n------ LIST OPERATIONS ------")
            print("1. Insert")
            print("2. Add")
            print("3. Remove")
            print("4. Delete")
            print("5. Search")
            print("6. Sort")
            print("7. Clear")
            print("8. Update")
            print("9. Display List")
            print("0. Back to Main Menu")

            ch = int(input("Enter your choice: "))

            if ch == 1:
                pos = int(input("Enter position: "))
                value = int(input("Enter value: "))
                numbers.insert(pos, value)
                print("After Insert:", numbers)

            elif ch == 2:
                value = int(input("Enter value: "))
                numbers.append(value)
                print("After Add:", numbers)

            elif ch == 3:
                value = int(input("Enter value to remove: "))
                if value in numbers:
                    numbers.remove(value)
                    print("After Remove:", numbers)
                else:
                    print("Element not found")

            elif ch == 4:
                pos = int(input("Enter index to delete: "))
                if 0 <= pos < len(numbers):
                    del numbers[pos]
                    print("After Delete:", numbers)
                else:
                    print("Invalid index")

            elif ch == 5:
                value = int(input("Enter value to search: "))
                if value in numbers:
                    print("Element Found")
                else:
                    print("Element Not Found")

            elif ch == 6:
                numbers.sort()
                print("Sorted List:", numbers)

            elif ch == 7:
                numbers.clear()
                print("List Cleared:", numbers)

            elif ch == 8:
                pos = int(input("Enter index to update: "))
                if 0 <= pos < len(numbers):
                    value = int(input("Enter new value: "))
                    numbers[pos] = value
                    print("Updated List:", numbers)
                else:
                    print("Invalid index")

            elif ch == 9:
                print("List:", numbers)

            elif ch == 0:
                break

            else:
                print("Invalid Choice")


    # 2. DICTIONARY OPERATIONS

    elif choice == 2:

        student = {
            "name": "Manali",
            "age": 20,
            "city": "Nashik"
        }

        while True:

            print("\n------ DICTIONARY OPERATIONS ------")
            print("1. Add")
            print("2. Update")
            print("3. Remove")
            print("4. Delete")
            print("5. Search")
            print("6. Display")
            print("0. Back to Main Menu")

            ch = int(input("Enter your choice: "))

            if ch == 1:
                key = input("Enter key: ")
                value = input("Enter value: ")
                student[key] = value
                print(student)

            elif ch == 2:
                key = input("Enter key: ")
                if key in student:
                    value = input("Enter new value: ")
                    student.update({key: value})
                    print(student)
                else:
                    print("Key not found")

            elif ch == 3:
                key = input("Enter key to remove: ")
                if key in student:
                    student.pop(key)
                    print(student)
                else:
                    print("Key not found")

            elif ch == 4:
                key = input("Enter key to delete: ")
                if key in student:
                    del student[key]
                    print(student)
                else:
                    print("Key not found")

            elif ch == 5:
                key = input("Enter key to search: ")
                if key in student:
                    print("Key Found")
                    print("Value:", student[key])
                else:
                    print("Key Not Found")

            elif ch == 6:
                print("Dictionary:", student)
                print("Keys:", student.keys())
                print("Values:", student.values())

            elif ch == 0:
                break

            else:
                print("Invalid Choice")


    # 3. BREAK STATEMENT

    elif choice == 3:

        print("\nBREAK STATEMENT")

        for i in range(1, 6):
            if i == 3:
                break
            print(i)


    # 4. CONTINUE STATEMENT

    elif choice == 4:

        print("\nCONTINUE STATEMENT")

        for i in range(1, 6):
            if i == 3:
                continue
            print(i)


    # 5. PASS STATEMENT

    elif choice == 5:

        print("\nPASS STATEMENT")

        for i in range(1, 6):
            if i == 3:
                pass
            print(i)


    # 6. PRIME NUMBER

    elif choice == 6:

        num = int(input("Enter a number: "))

        if num <= 1:
            print("Not a Prime Number")

        else:
            for i in range(2, num):
                if num % i == 0:
                    print("Not a Prime Number")
                    break
            else:
                print("Prime Number")


    # 7. FACTORIAL

    elif choice == 7:

        num = int(input("Enter a number: "))

        if num < 0:
            print("Factorial is not defined for negative numbers")

        else:
            fact = 1

            for i in range(1, num + 1):
                fact = fact * i

            print("Factorial =", fact)


    # 8. REVERSE A NUMBER

    elif choice == 8:

        num = int(input("Enter a number: "))

        rev = 0
        temp = abs(num)

        while temp > 0:
            digit = temp % 10
            rev = rev * 10 + digit
            temp = temp // 10

        if num < 0:
            rev = -rev

        print("Reverse =", rev)


    # 9. TOTAL SUM OF NUMBERS

    elif choice == 9:

        num = int(input("Enter a number: "))

        if num < 1:
            print("Enter a positive number")

        else:
            total = 0

            for i in range(1, num + 1):
                total = total + i

            print("Total Sum =", total)


    # 10. SUM OF DIGITS

    elif choice == 10:

        num = int(input("Enter a number: "))

        num = abs(num)
        total = 0

        while num > 0:
            digit = num % 10
            total = total + digit
            num = num // 10

        print("Sum of Digits =", total)


    # 0. EXIT

    elif choice == 0:

        print("Program Exited Successfully!")
        break


    else:
        print("Invalid Choice! Please try again.")