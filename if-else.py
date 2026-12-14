# #task1
# k=int(input("Enter a Number:"))
# if k>0 :
#     print("Number is Positive")

# elif k<0 :

#     print("Number is Negative")

# else :

#     print("Number is zeroo")

# #task2

# n1=int(input("Enter  Number:"))

# if n1%2==0 :

#     print("Number is Even")

# else :
#     print("Number is Odd")

# #task3

# n1=int(input("Enter number:"))

# if n1%5==0 :
#     print("Number is divisble by 5")
# else :
#     print("Number is not divisble by 5")

#task 4
# n1=int(input("Enter Age:"))
# if n1 >=18 :
#     print("You are Eligible to Vote!")
# else :
#     print("You are not eligible to Vote!")

#task 5
# n1=int(input("Enter a Number 1:"))
# n2=int(input("Enter a Number 2:"))
# if n1>n2 :
#     print("Number 1 is Greater")
# elif n1<n2 :
#     print("Number 2 is Greater")

#task 6
# n1=int(input("Enter a Number :"))
# if n1==0 :
#     print("Number is Zero")
# else :
#     print("Number is not Zero")

#task 7 
# num = int(input("Enter a number: "))

# if num % 10 == 5:
#     print("Last digit is 5")
# else:
#     print("Last digit is not 5")

# task 8 
# username="manalipatil"
# password="@Manali123"
# username1=input("Enter Username:")
# password1=input("Enter Password:")
# if(username==username1 and password==password1) :
#     print("Login Successful")
# else :
#     print("Check your Username or Password")

#task 9

# n1=int(input("Enter Number:"))
# if( n1%2==0 and n1%3==0) :
#     print("Number is Divisible by Both 2 and 3")
# else :
#     print("Number is not diviisble by both 2 and 3 ")

#task 10

# n1=int(input("Enter Number:"))
# if n1%10==0 :
#     print("number is multiple of  10")

# PART B
#Task 1
# n1=int(input("Enter Number:"))
# if n1>0 :
#     print("Number is Positive")
# elif n1<0 :
#     print("Number is Negative")
# else :
#     print("Number is Zero")

#Task 2
# n1=int(input("Enter Number 1:"))
# n2=int(input("Enter Number 2:"))
# n3=int(input("Enter Number 3:"))
# if n1 > n2  and n1 > n3 :
#     print("n1 is greater",n1)
# elif n2 > n3 and n2 > n1 :
#     print("n2 is greater",n2)
# else :
#     print("n3 is greater",n3)

#task 3 
# s=int(input("Enter marks:"))
# if s>=90 or s<=100 :
#     print("Grade A+")
# elif s>=60 :
#     print("Grade B")
# elif s>=50 :
#     print("Grade C")
# else :
#     print("Grade D")

#task 4
print("ATM BANKING SYSTEM")
balance = int(input("Enter account balance: "))
withdraw = int(input("Enter withdrawal amount: "))

if withdraw <= 0:
    print("Error: Withdrawal amount must be greater than zero")

elif withdraw % 100 != 0:
    print("Error: Amount must be a multiple of 100")

elif withdraw > balance:
    print("Error: Insufficient balance")

else:
    balance = balance - withdraw
    print("Remaining balance:", balance)

#task  5

ch = input("Enter a character: ")

if ch.isupper():
    print("Uppercase")
elif ch.islower():
    print("Lowercase")
elif ch.isdigit():
    print("Digit")
else:
    print("Special symbol")

# task 6
a = int(input("Enter first angle: "))
b = int(input("Enter second angle: "))
c = int(input("Enter third angle: "))

if a > 0 and b > 0 and c > 0 and a + b + c == 180:
    print("Valid triangle")
else:
    print("Invalid triangle")

# task7
age = int(input("Enter age: "))
percentage = float(input("Enter graduation percentage: "))
backlogs = int(input("Enter number of backlogs: "))

if age < 21 or age > 30:
    print("Not eligible: Age must be between 21 and 30")

elif percentage < 60:
    print("Not eligible: Graduation percentage must be at least 60%")

elif backlogs != 0:
    print("Not eligible: Backlogs must be zero")

else:
    print("Eligible for Interview")

#task 8
num = int(input("Enter a number: "))

if num % 2 == 0 and num % 3 == 0:
    print("Divisible by both 2 and 3")

elif num % 2 == 0:
    print("Divisible by 2 only")

elif num % 3 == 0:
    print("Divisible by 3 only")

else:
    print("Not divisible by 2 or 3")

# task 9
salary = int(input("Enter salary: "))
service = int(input("Enter years of service: "))

if service >= 10:
    bonus = salary * 10 / 100

elif service >= 5:
    bonus = salary * 5 / 100

else:
    bonus = 0

total = salary + bonus

print("Bonus:", bonus)
print("Total salary:", total)

#task 10
cp = int(input("Enter cost price: "))
sp = int(input("Enter selling price: "))

if sp > cp:
    profit = sp - cp
    print("Profit:", profit)

elif cp > sp:
    loss = cp - sp
    print("Loss:", loss)

else:
    print("No profit, No loss")