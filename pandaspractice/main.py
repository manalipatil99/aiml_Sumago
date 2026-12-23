#Task 1 
import pandas as pd

#Task 2
# data=pd.Series([10,20,30,40,50])
# print(data)
# #Task 3

# data1=pd.Series([1,2,3,4,5])
# print(data1)

# #Task 4
# d=pd.Series(["A","B","C","D"],index=["m1","m2","m3","m4"])
# # print(d)

# #Task 5 
# print(d["m4"])

# #Task 6
# dict1={"name":["Nilesh","Yash"],
#        "city":["Nashik","Pune"],
#        "course":["AIML","AIDS"],
#        "age":[34,21]}
# s2=pd.Series(dict1)
# print("Dictionary using series:",s2)

# #Task 7
# print("Shape of Series s2 is:",s2.shape)

#Task 8
dict2={"name":["Rahul","Aman","Priya","Neha","Rohit"],
       "City":["Nashik","Pune","Mumbai","Nashik","Pune"],
       "Course":["AIML","DA","AIML","DA","AIML"],
       "Marks":[85,90,75,95,80]}
#Task 9 
df1=pd.DataFrame(dict2)
# print(df1)

#Task 10 
# print("Names from dict2:",df1.name)

#Task 11
# print("Names and Marks from dict2:\n",df1.name,df1.Marks)

#Task 12
# print("Name of First Student:",df1["name"][0])

# #Task 13
# print("Column Names are:",df1.columns)

# #Task 14
# print("Totalno. of Rowsand Columns:",df1.shape)
# print("Total No. of Rows:",df1.shape[0])
# print("Total No. of Columns:",df1.shape[1])

# #Task 15
# print("Datatypes of Each Column:",df1.dtypes)

# #Task 16

p1=pd.read_csv("cars.csv")

# #Task 17
# print("First Five Rows:",p1.head())

# #Task 18

# print("Last Five Rows:",p1.tail())

# #Task 19
# print("First Ten Rows:",p1.head(10))

# #Task 20
# print("Last three Rows:",p1.tail(3))

# #Task 21
# print("Total No. of Records:",len(p1))

# #Task 22

# print("Complete Information:",p1.info())

# #Task 23
# print("Statistical Summary:",p1.describe())

# #Task 24
# print("Average Value:",p1['symboling'].mean())

# #Task 25

# print("Unique Value:",p1['fuel-type'].unique())

# #Task 26
# print("Occureneces of Engine Type(value Counts):",p1['engine-type'].value_counts())

# #Task 27
# print("Total no. of Duplicate Rows:",p1['fuel-type'].duplicated().sum())

# #Task 28

# print("Number of Null Values:",p1.isnull().sum())

# #Task 29

# print("Indexes of BMW Cars:", p1[p1["make"] == "bmw"].index)

#Task 30 
p1["width"]=p1["width"].round(0)
p1["area"]=p1["width"]*p1["height"]
print(p1[["width","height","area"]])
