#TASK1
# l=[10,20,30,40,40]
# print(l)
# print(l[2])
# print(len(l))


# if len(l)==0:
#     print("length of L is Empty")

# else:
#     print("length is not empty") 
#TASK2

# y_list = [10, 20, 30, 40, 50]
# print(y_list)
# y_list[1]=200
# print(y_list)
# y_list.append(600)
# print(y_list)
# y_list.insert(2,300)
# print(y_list)
# y_list.remove(600)
# print(y_list)
# y_list.pop(0)
# print(y_list)
#TASK3
my_list = [10, 20, 30, 40, 50]
total=sum(my_list)
avg=total/len(my_list)
print("Total is:",total)
print("Average is:",avg)
#TASK4
# l=[8,2,15,1,9]
# small=min(l)
# large=max(l)
# print("Smallest Number is:",small)
# print("Largest Number is:",large)
# TASK5
# sports=['cricket','Football','Hockey','Football','Tennis']
# print(sports)
# print("Total count is:", sports.count('Football'))
#TASK6
# a=[1,2]
# b=[3,4]
# c=a+b
# print(c)
#TASK7
# list1 = [10, 20, [300, 400, [5000, 6000], 500], 30, 40]
# print(list1)
# list1[2][2].insert(2,7000)
# print(list1)
#TASK8
# num = [23, 34, 'hello', 32, 56]
# count=len(num)
# print("Total Count is:",count)
# #TASK9
# num=[23,34,'hello',32,56]
# num.reverse()
# print(num)
#TASK10
# list1 = [5, 10, 15, 20, 25, 50, 20]

# if 20 in list1:
#     r=list1.index(20)
#     list1[r]=200
# print(list1)

# Task 1 - 10/12/2026
my_list = [10, 20, 30, 40, 50]
print("Third element:", my_list[2])
print("List length:", len(my_list))
if len(my_list) == 0:
    print("List is empty")
else:
    print("List is not empty")



# Task 2 - 10/12/2026
my_list = [10, 20, 30, 40, 50]

my_list[1] = 200
print("After changing second element:", my_list)
my_list.append(600)
print("After appending 600:", my_list)
my_list.insert(2, 300)
print("After inserting 300 at index 2:", my_list)
my_list.remove(600)
print("After removing 600:", my_list)
my_list.pop(0)
print("After removing index 0:", my_list)



# Task 3 - 10/12/2026
my_list = [10, 20, 30, 40, 50]
total = sum(my_list)
average = total / len(my_list)

print("Sum:", total)
print("Average:", average)


# Task 4 - 10/12/2026
numbers = [8, 2, 15, 1, 9]
largest = max(numbers)
smallest = min(numbers)
print("Largest:", largest)
print("Smallest:", smallest)

# Task 5 - 10/12/2026
sports = ['Cricket', 'Football', 'Hockey', 'Football', 'Tennis']
football_count = sports.count('Football')
print("Football count:", football_count)

# Task 6 - 10/12/2026
list_a = [1, 2]
list_b = [3, 4]
combined_list = list_a + list_b
print("Combined list:", combined_list)

# Task 7 - 10/12/2026
list1 = [10, 20, [300, 400, [5000, 6000], 500], 30, 40]
list1[2][2].append(7000)
print("Updated list:", list1)


# Task 8 - 10/12/2026
num = [23, 34, 'hello', 32, 56]
count = len(num)
print("Number of items:", count)

# Task 9 - 10/12/2026
num = [23, 34, 'hello', 32, 56]
reversed_list = num[::-1]
print("Reversed list:", reversed_list)


# Task 10 - 10/12/2026
list1 = [5, 10, 15, 20, 25, 50, 20]
if 20 in list1:
    index = list1.index(20)
    list1[index] = 200
print("Updated list:", list1)





#task 1 ft 17-12-26

# Task 26 - 17/12/2026
a = [12, 45, 8, 30, 19]
print("Number of elements:", len(a))
print("Total:", sum(a))
print("Largest value:", max(a))
print("Smallest value:", min(a))

# Task 27 - 17/12/2026
a = [150, 10, 40, 20, 30]
print("Original list:", a)
print("Ascending order:", sorted(a))
print("Descending order:", sorted(a, reverse=True))

# Task 28 - 17/12/2026
tuple_values = (10, 20, 30, 40)
word = "Python"
tuple_list = list(tuple_values)
word_list = list(word)
print("List from tuple:", tuple_list)
print("List from string:", word_list)

# Task 29 - 17/12/2026
a = [5, 10]
b = [1, 2, 3]
print("Any value in a is true:", any(a))
print("All values in a are true:", all(a))
print("Any value in b is true:", any(b))
print("All values in b are true:", all(b))

# Task 30 - 17/12/2026
a = [40, 10, 30, 20]
a.sort(reverse=True)
print("After sorting in descending order:", a)
a.reverse()
print("After reversing:", a)

# C. Indexing and slicing

# Task 13 - 17/12/2026
a = [10, 20, 30, 40, 50, 60, 70, 80]
print("First element:", a[0])
print("Last element:", a[-1])


# Task 14 - 17/12/2026
print("First three elements:", a[:3])
print("Last three elements:", a[-3:])
print("Elements from 30 to 60:", a[2:6])


# Task 15 - 17/12/2026
print("Alternate elements from index 0:", a[::2])
print("Alternate elements from index 1:", a[1::2])
print("Reversed list:", a[::-1])


# Task 16 - 17/12/2026
a = [[100, 110, 120], [70, 80, 90], [40, 50, 60], [10, 20, 30]]
print("80:", a[1][1])
print("30:", a[3][2])
print("First two inner lists:", a[:2])
print("Inner lists in reverse order:", a[::-1])


# Task 17 - 17/12/2026
word = input("Enter a word with at least six characters: ")
print("First three characters:", word[:3])
print("Last three characters:", word[-3:])
print("Reversed word:", word[::-1])
print("Is the word the same as its reverse:", word == word[::-1])


# Task 18 - 17/12/2026
a = (15, 10, 15, 20, 25, 30, 35, 40)
print("Last three elements:", a[-3:])
print("30, 25, 20 in reverse order:", a[-3:-6:-1])


# D. Mixed practicals and f-strings

# Task 19 - 17/12/2026
student_name = input("Enter student name: ")
mark1 = float(input("Enter mark for subject 1: "))
mark2 = float(input("Enter mark for subject 2: "))
mark3 = float(input("Enter mark for subject 3: "))

marks = [mark1, mark2, mark3]
total = sum(marks)
average = total / len(marks)

print(f"Student: {student_name}, Total: {total}, Average: {average}")


# Task 20 - 17/12/2026
price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))

total = price * quantity
discount = total * 0.10
final_bill = total - discount

print(f"Final bill after 10% discount: {final_bill:.2f}")


# Task 21 - 17/12/2026
a = [10, 20, 30, 40, 50, 60]
middle_four = a[1:5]
print("Middle four elements:", middle_four)
print("Sum:", sum(middle_four))


# Task 22 - 17/12/2026
a = [5, 10, 15, 20]
b = a.copy()
b.append(25)

print("Original list:", a)
print("Copied list:", b)


# Task 23 - 17/12/2026
names = input("Enter names separated by spaces: ").split()
print("Number of names:", len(names))
print("Names in reverse order:", names[::-1])


# Task 24 - 17/12/2026
city = input("Enter a city: ")
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9 / 5) + 32

print(f"Temperature in {city}: {celsius} C = {fahrenheit} F")


# Task 25 - 17/12/2026
product_name = input("Enter product name: ")
price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))

product = [product_name, price, quantity]
total_cost = product[1] * product[2]

print(f"Product: {product[0]}, Total cost: {total_cost:.2f}")
