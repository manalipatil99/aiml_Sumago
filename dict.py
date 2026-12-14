#Task1
data={"Name":"John","Age":25,"City":"Mumbai"}
print(data)
#Task2
stud={"Name":"manali","Course":"IT"}
print(stud["Name"])
print(stud["Course"])
#Task3
stud.update({"email":"amit@gmail.com"})
print(stud["email"])
#Task4
data.update({"Age":30})
print(data)
#Task5
stud.pop("Course")
print(stud)
#task6
print(len(stud))
#Task7
stud={"name":"yash","age":20}

if 'salary' in stud:
    print("salary is present")
else:
    print("salary is not present")
#task8
print(data.keys())
#task9
print(data.values())
#task10
student={"name":"yash","age":20,"course":"IT"}
for i in student:
    print(i,":",student[i])

#task11
lst = [1, 2, 3, 2, 1, 2, 4, 3]

freq = {}

for i in lst:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1

print(freq)

#task12
stud={"yash":50,"aman":60,"arjun":70}
high=max(stud.values())
low=min(stud.values())
print("highest value:",high)    
print("lowest value:",low)    

#task13
products={"laptop":30000,"mobile":700000,"washingmachine":300000}
g=sum(products.values())
print("sum is:",g)

#task14
stud1={"yash":50,"aman":60,"arjun":70}
stud2={"sakshi":70,"manali":80,"priya":90}
print(sum(stud1.values())+sum(stud2.values()))
# TASK 15: Dictionary Comprehension
squares = {i: i**2 for i in range(1, 11)}
print("15. Squares:", squares)


# TASK 16: Character Frequency Counter
s = input("\nEnter a string: ")
d = {}

for i in s:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1

print("16. Character Frequency:", d)


# TASK 17: Invert Dictionary
d = {"a": 1, "b": 2, "c": 3}
new = {}

for k, v in d.items():
    new[v] = k

print("\n17. Inverted Dictionary:", new)


# TASK 18: Store Employee Information
emp = {
    101: {"name": "Yash", "salary": 25000},
    102: {"name": "Rahul", "salary": 30000},
    103: {"name": "Amit", "salary": 35000}
}

print("\n18. Employee Information:", emp)
print("Employee 101:", emp[101])
print("Employee Name:", emp[101]["name"])
print("Employee Salary:", emp[101]["salary"])


# TASK 19: Word Frequency Counter
s = input("\nEnter a sentence: ")
words = s.split()
d = {}

for i in words:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1

print("19. Word Frequency:", d)


# TASK 20: Inventory Management
inventory = {}

inventory["Laptop"] = 50000
inventory["Mouse"] = 500

inventory["Laptop"] = 55000

del inventory["Mouse"]

print("\n20. Inventory:", inventory)


# TASK 21: Student Grade System
marks = int(input("\nEnter marks: "))

if marks >= 90:
    grade = "A"
elif marks >= 75:
    grade = "B"
elif marks >= 60:
    grade = "C"
elif marks >= 40:
    grade = "D"
else:
    grade = "Fail"

print("21. Grade:", grade)


# TASK 22: Dictionary Sorting
d = {"c": 30, "a": 10, "b": 20}

print("\n22. Sorted by Keys:", dict(sorted(d.items())))

print("Sorted by Values:",
      dict(sorted(d.items(), key=lambda x: x[1])))


# TASK 23: Find Duplicate Values
d = {"a": 10, "b": 20, "c": 10, "d": 30, "e": 20}

seen = set()
duplicates = set()

for v in d.values():
    if v in seen:
        duplicates.add(v)
    else:
        seen.add(v)

print("\n23. Duplicate Values:", duplicates)


# TASK 24: Employee Salary Analysis
emp = {
    "Yash": 25000,
    "Rahul": 30000,
    "Amit": 40000,
    "Raj": 20000
}

salary = list(emp.values())

print("\n24. Highest Salary:", max(salary))
print("Lowest Salary:", min(salary))
print("Average Salary:", sum(salary) / len(salary))


# TASK 25: E-Commerce Cart
cart = {
    "Laptop": 50000,
    "Mouse": 500,
    "Keyboard": 1500,
    "Headphones": 2000
}

total = sum(cart.values())

high = max(cart, key=cart.get)
low = min(cart, key=cart.get)

print("\n25. Total Bill:", total)
print("Most Expensive:", high, cart[high])
print("Least Expensive:", low, cart[low])


