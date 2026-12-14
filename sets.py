# EXERCISE 1: Create a Set
s = {"Apple", "Mango", "Banana", "Orange"}
print("1. Set:", s)


# EXERCISE 2: Count Elements
colors = {"Red", "Blue", "Green", "Yellow"}
print("2. Number of elements:", len(colors))


# EXERCISE 3: Add an Element
s = {10, 20, 30}
s.add(40)
print("3. Updated Set:", s)


# EXERCISE 4: Add Multiple Elements
s = {"Python", "Java"}
s.update(["C++", "JavaScript"])
print("4. Updated Set:", s)


# EXERCISE 5: Remove an Element
s = {100, 200, 300, 400}
s.remove(300)
print("5. Updated Set:", s)


# EXERCISE 6: Check Element Exists
s = {"Apple", "Mango", "Banana"}
print("6. Mango exists:", "Mango" in s)


# EXERCISE 7: Clear a Set
s = {10, 20, 30, 40, 50}
s.clear()
print("7. Cleared Set:", s)


# EXERCISE 8: Union
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
print("8. Union:", A.union(B))


# EXERCISE 9: Intersection
A = {10, 20, 30, 40}
B = {30, 40, 50, 60}
print("9. Intersection:", A.intersection(B))


# EXERCISE 10: Difference
A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7}
print("10. A-B:", A.difference(B))


# EXERCISE 11: Symmetric Difference
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
print("11. Symmetric Difference:", A.symmetric_difference(B))


# EXERCISE 12: Remove Duplicates
lst = [10, 20, 30, 10, 20, 40, 50]
s = set(lst)
print("12. Unique Elements:", s)


# EXERCISE 13: Common Students
python = {"Yash", "Rahul", "Amit", "Raj"}
java = {"Amit", "Raj", "Sneha", "Priya"}
print("13. Common Students:", python.intersection(java))


# EXERCISE 14: Subset
A = {1, 2}
B = {1, 2, 3, 4, 5}
print("14. A is subset of B:", A.issubset(B))


# EXERCISE 15: Superset
A = {1, 2, 3, 4, 5}
B = {2, 3}
print("15. A is superset of B:", A.issuperset(B))


# EXERCISE 16: Unique Website Visitors
visitors = ["user1", "user2", "user3", "user1", "user2", "user4"]
unique = set(visitors)
print("16. Unique Visitors:", unique)
print("Total Unique Visitors:", len(unique))


# EXERCISE 17: Common Skills
emp1 = {"Python", "Java", "SQL", "HTML"}
emp2 = {"Python", "C++", "SQL", "CSS"}
print("17. Common Skills:", emp1.intersection(emp2))


# EXERCISE 18: Products Available in Only One Store
store1 = {"Laptop", "Mouse", "Keyboard", "Monitor"}
store2 = {"Laptop", "Mouse", "Printer", "Speaker"}
print("18. Products in Only One Store:", store1.symmetric_difference(store2))


# EXERCISE 19: Attendance Analysis
present = {"Yash", "Rahul", "Amit", "Raj"}
absent = {"Sneha", "Priya", "Raj"}

print("19. Present:", present - absent)
print("Absent:", absent - present)
print("Present in Both Lists:", present.intersection(absent))


# EXERCISE 20: Unique Words in a Sentence
sentence = input("\nEnter a sentence: ")
words = sentence.split()
unique_words = set(words)
print("20. Unique Words:", unique_words)


# CHALLENGE 1: Second Largest Unique Number
lst = [10, 20, 30, 20, 40, 50, 50]
s = sorted(set(lst))

if len(s) >= 2:
    print("\nChallenge 1. Second Largest:", s[-2])
else:
    print("\nChallenge 1. Not enough unique numbers")


# CHALLENGE 2: Count Unique Vowels
sentence = input("\nEnter a sentence: ").lower()
vowels = {"a", "e", "i", "o", "u"}

found = set()

for i in sentence:
    if i in vowels:
        found.add(i)

print("Challenge 2. Unique Vowels:", found)
print("Total Unique Vowels:", len(found))


# CHALLENGE 3: Common Words Between Two Sentences
s1 = input("\nEnter first sentence: ").lower()
s2 = input("Enter second sentence: ").lower()

words1 = set(s1.split())
words2 = set(s2.split())

print("Challenge 3. Common Words:", words1.intersection(words2))


# CHALLENGE 4: Check Anagrams Using Sets
s1 = input("\nEnter first string: ").lower()
s2 = input("Enter second string: ").lower()

if set(s1) == set(s2):
    print("Challenge 4. Anagrams")
else:
    print("Challenge 4. Not Anagrams")


# CHALLENGE 5: Unique Characters
s = input("\nEnter a string: ")
unique = set(s)

print("Challenge 5. Unique Characters:", unique)
print("Total Unique Characters:", len(unique))

print("hello world")
if a=b:
    print

else:
    print("succesfullly done")