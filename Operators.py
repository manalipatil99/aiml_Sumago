name, age = input("Enter name and age: ").split(",")
age = int(age)
print("Employee Name is: ", name)
print("Employee Age is: ", age)

#arithmetic Operators
a=20
b=30
print("Addition is:",a+b)
print("subtraction is:",a-b)
print("Multiplication is :",a*b)
print("division is:",a/b)
print("floor division is:",a//b)

#comparison Operators
print(a<b)
print(a>b)
print(a>=b)
print(a<=b)

#logical operator
print(a>b and a<=b)
print(a<b or a<=b)

#Assignment Operators
a=30
print(a)
a+=7
print(a)
a-=3
print(a)
#TASK1
a=20
b=30
print("Addition is:",a+b)
print("subtraction is:",a-b)
print("Multiplication is :",a*b)
print("division is:",a/b)
print("floor division is:",a//b)
#TASK2
C=int(input("Enter a Number:"))
print("Square of the number is:",C**2)
print("Cube of a Number is:",C**3)
#TASK3
c=int(input("Enter a Integer Number:"))
if(c%2==0):
    print("Even Number")
else:
    print("Odd Number")
#TASK4
mark1=int(input("Enter Marks of Subject 1:"))
mark2=int(input("Enter Marks of Subject 2:"))
mark3=int(input("Enter Marks of Subject 3:"))
mark4=int(input("Enter Marks of Subject 4:"))
mark5=int(input("Enter Marks of Subject 5:"))
total=(mark1+mark2+mark3+mark4+mark5)/500
avg=(total)/5
print("total is:",total)
print("Average is:",avg)

#TASK5
total_seconds = int(input("Enter total seconds: "))

hours = total_seconds // 3600
remaining_seconds = total_seconds % 3600

minutes = remaining_seconds // 60
seconds = remaining_seconds % 60

print("Hours:", hours)
print("Minutes:", minutes)
print("Seconds:", seconds)

#TASK6
n1=int(input("Enter a Number1:"))
n2=int(input("Enter a Number2:"))
if(n1==n2):
    print("Both Numbers are Equal")
if(n1!=n2):
    print("Both Numbers are Not Equal")

#TASK7
    age=int(input("Enter your age:"))
    if(age>=18):
        print("You are eligible to vote")
    else:
        print("You are not eligible to vote")

#TASK8
n1=int(input("Enter a Number1:"))
n2=int(input("Enter a Number2:"))
if(n1>n2):
    print("n1 is greater",n1)
else:
    print("n2 is greater",n2)

#TASK9
m=int(input("Enter Marks of a Student:"))
if(m>=35):
    print("Student is Pass",m)
else:
    print("Student is Fail",m)

#TASK10
P=int(input("Enter Amount:"))
if(P>=1000):
    print("price is within the range:True")
else:
    print("price is not within the range:False",P)

#TASK11
n=int(input("Enter a Number:"))
if(n>=1 and n<=100):
    print("Number is within the range:True")
else:
    print("Number is not within the range:False",n)

#TASK12
x=int(input("Enter a Number:"))
if(x>=18):
    print("You are eligible to vote:TRUE")
else:
    print("You are not eligible to vote:FALSE",x)

#TASK13

#TASK15
value=int(input("Enter a Number:"))
print("original value is:",value)
print("After Reverse value is:",~value)

#TASK16
m=50
print("original value is:",m)
m+=100
print("After Increment value is:",m)

#TASK17
balance=float(input("Enter your account balance: "))
withdrawal=float(input("Enter the amount to withdraw: "))
balance-=withdrawal
print("Remaining balance: ", balance)

#TASK18
n=5
n*=4
print("After Multiplication value is:",n)

#TASK19
n=100
n//=3
print("After Floor Division value is:",n)

#TASK20
n=10
n**=2
print("After Exponentiation value is:",n)

#TASK21
l={'java','c','c++','python'}
print("Set of Languages:",l)
if('java' in l):
    print("java is present in the set")
else:
    print("java is not present in the set")

#TASK22
w=input("Enter a word:")
if(' l' in w):
    print("word is present in the set")
else:
    print("word is not present in the set")
#TASKK23
p={'yash','manali','om','siddhi'}
c=input("Enter a name:")
if(c in p):
    print("name is present in the set")
else:
    print("name is not present in the set") 

#TASK24
details={'name':'yash','age':20,'city':'pune'}
key=input("Enter a key:")
if(key in details):
    print("key is present in the dictionary")
else:
    print("key is not present in the dictionary")

#TASK25
a={1,2,3,4,5}
b=a
print("a is same as b:",a is b)

#TASK26
a={1,2,3,4,5}
b={1,2,3,4,5}
if(a==b):
    print("a is equal to b")
else:
    print("a is not equal to b")

#TASK27
result=none
if(result ==none):
    print("True")

#TASK28
n1=int(input("Enter a Number1:"))
n2=int(input("Enter a Number2:"))
print(n1 & n2)
print(n1 | n2)
print(n1 ^ n2)

#TASK29
n1=int(input("Enter a Number1:"))
print("shift by 2 left",n1<<2)
print("shift by 2 right",n1>>2)

#TASK30

n = int(input("Enter an integer: "))

result = n & 1

print("n & 1 =", result)

if result == 0:
    print(n, "is even")
else:
    print(n, "is odd")