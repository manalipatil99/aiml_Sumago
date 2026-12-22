# SECTION A - USER DEFINED FUNCTIONS (EASY)

# Task 1
def first():
    print("Welcome to Python")

first()

# Task 2
def add(a, b):
    return a + b

print("Addition:", add(4, 5))

# Task 3
def op():
    a = int(input("Enter a Number: "))
    square = a ** 2
    cube = a ** 3
    print("Square of Number is:", square)
    print("Cube of Number is:", cube)

op()

# Task 4
def even_or_odd(num):
    if num % 2 == 0:
        print("Number is Even")
    else:
        print("Number is Odd")

even_or_odd(88)

# Task 5
def largest_of_two(a, b):
    if a > b:
        print("Largest Number is:", a)
    elif b > a:
        print("Largest Number is:", b)
    else:
        print("Both Numbers are Equal")

largest_of_two(10, 20)

# Task 6
def num_is_positive_negative_or_zero(num):
    if num > 0:
        print(f"{num} is Positive")
    elif num < 0:
        print(f"{num} is Negative")
    else:
        print(f"{num} is Zero")

num_is_positive_negative_or_zero(5)
num_is_positive_negative_or_zero(-3)
num_is_positive_negative_or_zero(0)

# Task 7
def area_of_rectangle(length, width):
    area = length * width
    print("Area of Rectangle is:", area)

area_of_rectangle(5, 10)

# Task 8
def celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    print(f"{celsius}°C is equal to {fahrenheit}°F")

celsius_to_fahrenheit(25)

# SECTION B - TYPES OF USER DEFINED FUNCTIONS

# Task 9
# Without arguments and without return value

def multi():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print("Multiplication is:", a * b)

multi()

# Task 10
# Without arguments and without return value

def marks():
    mark = int(input("Enter student marks: "))

    if mark >= 35:
        print("PASSED")
    else:
        print("FAILED")

marks()

# Task 11
# With arguments and without return value

def table(num):
    for i in range(1, 11):
        print(f"{num} x {i} = {num*i}")

table(5)

# Task 12
# With arguments and without return value

def string_reverse(k):
    print("Reversed string:", k[::-1])

string_reverse("Python")

# Task 13
# Without arguments and with return value

def cal_avg():
    n1 = int(input("Enter first number: "))
    n2 = int(input("Enter second number: "))
    n3 = int(input("Enter third number: "))

    avg = (n1 + n2 + n3) / 3
    return avg

print("Average:", cal_avg())

# Task 14
# Without arguments and with return value

def factorial():
    num = int(input("Enter a number: "))
    fact = 1

    for i in range(1, num + 1):
        fact = fact * i

    return fact

print("Factorial is:", factorial())

# Task 15
# With arguments and with return value

def list_ele_sum(lst):
    return sum(lst)

numbers = [10, 20, 30, 40, 50]
print("Sum of elements:", list_ele_sum(numbers))

# Task 16
# With arguments and with return value

def check_vowels(k):
    count = 0

    for ch in k.lower():
        if ch in 'aeiou':
            count += 1

    return count

print("Total number of vowels:", check_vowels("Manali"))

# SECTION C - USER DEFINED FUNCTIONS (MEDIUM)

# Task 17
def check_prime():
    k = int(input("Enter a number: "))

    if k > 1:
        for i in range(2, k):
            if k % i == 0:
                print(k, "is not a prime number")
                break
        else:
            print(k, "is a prime number")
    else:
        print(k, "is not a prime number")

check_prime()

# Task 18
def check_palindrome():
    k = input("Enter a string: ")

    if k == k[::-1]:
        print(k, "is a palindrome")
    else:
        print(k, "is not a palindrome")

check_palindrome()

# Task 19
def count_even_odd(lst):
    even = 0
    odd = 0

    for num in lst:
        if num % 2 == 0:
            even += 1
        else:
            odd += 1

    print("Even numbers:", even)
    print("Odd numbers:", odd)

count_even_odd([10, 15, 20, 25, 30])

# Task 20
def cal_percentage():
    n1 = int(input("Enter marks for subject 1: "))
    n2 = int(input("Enter marks for subject 2: "))
    n3 = int(input("Enter marks for subject 3: "))
    n4 = int(input("Enter marks for subject 4: "))
    n5 = int(input("Enter marks for subject 5: "))

    total = n1 + n2 + n3 + n4 + n5
    percentage = (total / 500) * 100

    print("Total marks:", total)
    print("Percentage:", percentage, "%")

    if percentage >= 90:
        print("Grade: A+")
    elif percentage >= 80:
        print("Grade: A")
    elif percentage >= 50:
        print("Grade: B")
    elif percentage >= 35:
        print("Grade: C")
    else:
        print("Grade: D")

cal_percentage()

# Task 21
def add(a, b):
    print("Addition:", a + b)

def sub(a, b):
    print("Subtraction:", a - b)

def mul(a, b):
    print("Multiplication:", a * b)

def div(a, b):
    if b != 0:
        print("Division:", a / b)
    else:
        print("Cannot divide by zero")


a = int(input("Enter Number 1: "))
b = int(input("Enter Number 2: "))

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

ch = int(input("Enter Choice: "))

if ch == 1:
    add(a, b)
elif ch == 2:
    sub(a, b)
elif ch == 3:
    mul(a, b)
elif ch == 4:
    div(a, b)
else:
    print("Invalid Choice")

# Task 22
def add(*args):
    total = 0

    for num in args:
        total = total + num

    print("Sum is:", total)

add(10, 20, 30, 40, 50)

# Task 23
def student_details(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

student_details(
    name="Student",
    age=20,
    course="B.Tech IT",
    marks=85
)

# SECTION D - LAMBDA FUNCTIONS (EASY)

# Task 24
add = lambda x, y: x + y

print("Addition:", add(10, 20))

# Task 25
square = lambda x: x ** 2

print("Square:", square(20))

# Task 26
even_odd = lambda x: "Even" if x % 2 == 0 else "Odd"

print(even_odd(7))

# Task 27
largest_of_two = lambda x, y: f"{x} is greater" if x > y else f"{y} is greater" if y > x else "Both numbers are equal"

print(largest_of_two(10, 20))

# Task 28
discount = lambda price: price - (price * 10 / 100)

print("Final Price:", discount(2000))

# SECTION E - LAMBDA FUNCTIONS (MEDIUM)

# Task 29
largest_of_three = lambda x, y, z: max(x, y, z)

print("Largest Number:", largest_of_three(12, 24, 47))

# Task 30
pass_or_fail = lambda x: "Student is Passed" if x >= 35 else "Student is Failed"

print(pass_or_fail(70))

# Task 31
palindrome = lambda x: "Palindrome" if x == x[::-1] else "Not Palindrome"

print(palindrome("madam"))

# Task 32
count_vowels = lambda x: sum(1 for ch in x.lower() if ch in 'aeiou')

print("Total vowels:", count_vowels("Manali"))

# Task 33
salary = lambda x: x + (x * 10 / 100)

print("Final Salary:", salary(20000))
