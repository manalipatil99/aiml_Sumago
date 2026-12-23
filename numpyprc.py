# #Task1 
import numpy as np

# arr = np.array([10, 20, 30, 40, 50])

# print("Array:", arr)

# #Task2

# zero_arr = np.array(100)
# print(zero_arr)

# #Task 3

# arr_1D = np.array([0,1,2,3,4,5,6,7,8,9])
# print("Array:",arr_1D)
# print("Dimension:",arr_1D.ndim)
# print("Shape:",arr_1D.shape)

# #Task 4

# arr_2D=np.array([[10,20,30],[40,50,60]])
# print("Array:",arr_2D)
# print("Dimensions:",arr_2D.ndim)

# #Task 5

# arr_3D=np.array([[[10,20,30],[40,50,60]],[[1,2,3],[4,5,6]]])
# print("Array:",arr_3D)
# print("Shape:",arr_3D.shape)

# #Task 6

# oneD=np.array([1,2,3,4,5])
# twoD=np.array([[10,20,30],[40,50,60]])
# threeD=np.array([[[4,5,6],[7,8,9]],[[10,11,12],[13,14,15]]])
# print("Dimension of 1D array is:", oneD.ndim)
# print("Dimension of 2D array is:", twoD.ndim)
# print("Dimension of 3D array is:", threeD.ndim)

#Task 7 

# oneD=np.array([1,2,3,4,5])
# twoD=np.array([[10,20,30],[40,50,60]])
# threeD=np.array([[[4,5,6],[7,8,9]],[[10,11,12],[13,14,15]]])
# print("Shape of oneD is:",oneD.shape)
# print("shape of twoD is:",twoD.shape)
# print("shape of threeD is:",threeD.shape)

# #Task 8

# salary=np.array([15000,20000,25000,30000,35000])
# print("Salary:",salary)
# print("Array type is:",salary.dtype)
# print("Dimensions are:",salary.ndim)
# print("Array Shape is:",salary.shape)

# #Task 9
# num1=np.array([1,2,3,44,5])
# num2=np.array([12.23,45.66,78.99])
# num3=np.array(["yash","om","nishu"])
# print("Integer Array:",num1)
# print("Floating Array:",num2)
# print("String Array:",num3)


#Task 10
# marks=np.array([[10,20,30],[40,50,60],[70,80,90],[100,110,120]])
# print("Array is:",marks)
# print("Dimensions:",marks.ndim)
# print("Shape :",marks.shape)
# print('Data type:',marks.dtype)

#Task 11
# arr = np.array([10, 20, 30, 40, 50, 60])
# print("First Element:",arr[0])
# print("Third Elemnt:",arr[2])
# print("Last Element:",arr[-1])
# print("last Second Eleemnt:",arr[-2])

# #Task 12
# arr1=[1,2,3,4,5,6,7,8,9,0]
# print("last one:",arr1[-1])
# print("last Second",arr1[-2])
# print("last third",arr1[-3])

#Task 13

# arr = np.array([
# [10, 20, 30],
# [40, 50, 60],
# [70, 80, 90]
# ])

# print("row 1:",arr[0])
# print("row 2:",arr[1])
# print("row 3 :",arr[2])

# #Task 14

# print("print 20:",arr[0,1])
# print("print 50",arr[1,1])
# print("print 90",arr[2,2])
# print("print 70",arr[2,0])

# #task 15

# arr = np.array([
# [[1, 2, 3], [4, 5, 6]],
# [[7, 8, 9], [10, 11, 12]]
# ])

# print("first block:",arr[0])
# print("Second block:",arr[1])

#task 16

# arr = np.array([
# [[1, 2, 3], [4, 5, 6]],
# [[7, 8, 9], [10, 11, 12]]
# ])
# print("First Block:",arr[0])
# print("Second Block:",arr[1])

 #Task 17

# arr = np.array([
# [[1, 2, 3], [4, 5, 6]],
# [[7, 8, 9], [10, 11, 12]]
# ])
# #3,5,8,11
# print("print 3:",arr[0,0,2])
# print("Print 5:",arr[0,1,1])
# print("Print 8:",arr[1,0,1])
# print("Print 11:",arr[1,1,1])

#Task 18

# arr_3D=np.array([[[10,20,30],[100,200,300]],[[40,50,60],[500,600,700]]])

# print("last ele. of second block :",arr_3D[1,1,-1])

#Task 19

# arr1=np.array([10,20,30,40,50])
# print("Reverse Array:",arr1[::-1])

# #Task 20

# arr_3D=np.array([[[10,20,30]],[[70,80,90]]])
# print(arr_3D.shape)
# print("Reverse Block:",arr_3D[::-1])

#Task 21

# arr_3D=np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]],[[13,14,15],[16,17,18]]])

# print("first row from 1st Block:",arr_3D[0,0])
# print("second row from 2nd Block:",arr_3D[1,0])
# print("third row from 3rd Block:",arr_3D[2,0])

#Task 22

# arr_3D=np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]],[[13,14,15],[16,17,18]]])

# print("Second row from 1st Block:",arr_3D[0,1])
# print("Second row from 2nd Block:",arr_3D[1,1])
# print("Second row from 3rd Block:",arr_3D[2,1])

#Task 23

# arr_3D=np.array([[[1,2,3],[10,11,12]],[[4,5,6],[13,14,15]],[[7,8,9],[16,17,18]]])
# print(arr_3D[:,-1,:])

# #Task 24
# arr = np.array([
# [10, 20, 30, 40],
# [50, 60, 70, 80],
# [90, 100, 110, 120]
# ])
# print("All columns except 1st column:",arr[:,1:])

# #Task 25

# arr = np.array([
# [10, 20, 30, 40],
# [50, 60, 70, 80],
# [90, 100, 110, 120]
# ])
# print("first 2 columns:",arr[:,0:2])
# print("middle 2 columns:",arr[:,1:3])
# print("last 2 cloumns:",arr[:,2:4])

#Task 26
# sal=[200,300]
# bonus=[500,700]
# print("Adding Both:",sal+bonus)
# Salary=np.array([10000,15000,20000])
# bonus=np.array([1000,2000,3000])
# print("Add both lists:",Salary+bonus)

#Task 27
# salary = np.array([15000, 20000, 25000, 30000])
# bonus = np.array([1000, 2000, 3000, 4000])
# print("Salary of Each Employee is:",salary+bonus)

# #Task 28

# Salary = np.array([10000, 15000, 20000, 25000, 30000])

# Salary = Salary + 2000

# print("Updated Salaries:", Salary)

# #Task 29
# month1 = np.array([10000, 15000, 20000, 25000])
# month2 = np.array([5000, 10000, 15000, 20000])
# total_sales = month1 + month2

# print("Month 1 Sales:", month1)
# print("Month 2 Sales:", month2)
# print("Combined Sales:", total_sales)

#Task 30
# internal_marks=np.array([10,20,30,40])
# external_marks=np.array([25,27,28,28])
# print("Total Marks:",internal_marks+external_marks)

# #Task 31
# price=np.array([10,20,30,40,50])
# price_up=np.array([20,30,40,50,60])
# print("Price After Updating:",price+price_up)

# #Task 32
# sales = np.array([12000, 15000, 18000, 22000, 25000])
# sales_up=sales+5000
# print("Updated Sales:",sales_up)

# #Task 33
# arr1 = np.array([10, 20, 30, 40])
# arr2 = np.array([10.5, 20.5, 30.5, 40.5])
# print("Datatype of arr1:",arr1.dtype)
# print("Datatype of arr2:",arr2.dtype)

# #Task 34
# sal=np.array([1000,2000,3000,4000,5000,6000])
# print("Original Salary:",sal)
# sal+=1500
# print("Updated Salary:",sal)
# print("Datatype of Salary:",sal.dtype)
# print("Shape of Salary:",sal.shape)

arr_1D=np.array([1,2,3,4,5,6,7,8,9,10,11,12])

#Task 35

# print("reshape into 2*6:",arr_1D.reshape(2,6))

# #Task 36
# print("reshape into 3*4:",arr_1D.reshape(3,4))

#Task 37
# print("reshape into 4*3:",arr_1D.reshape(4,3))

# #Task 38
# print("reshape into 6*2:",arr_1D.reshape(6,2))

# #Task 39
# print("reshape into 12*1:",arr_1D.reshape(12,1))

# #Task 40

# arr=np.arange(1,13)
# arr_3D=arr.reshape(2,3,2)
# print("3D Array:")
# print(arr_3D)

# print("Shape:", arr_3D.shape)

# #Task 41
# arr=np.arange(1,13)
# print("reshaping in 2,6:",arr.reshape(2,6))
# print("reshaping in 3,4:",arr.reshape(3,4))
# print("reshaping in 4,3:",arr.reshape(4,3))
# print("reshaping in 6,2:",arr.reshape(6,2))

# #Task 42
# arr=np.arange(1,13)
# arr_3D=arr.reshape(1,4,3)
# print("Reshape in 1,4,3:",arr_3D)
# print("Shape :",arr_3D.ndim)

# #Task 43

# price=np.array([10,20,30,40,50,60,70,80,90,100])
# print("Reshape into 2 rows 5 columns:",price.reshape(2,5))
# print("Reshape into 5 rows 2 columns:",price.reshape(5,2))

# #Task 44


# arr_2D = np.array([10, 20, 30, 40, 50], ndmin=2)

# arr_3D = np.array([10, 20, 30, 40, 50], ndmin=3)

# arr_4D = np.array([10, 20, 30, 40, 50], ndmin=4)

# print("2D Array:")
# print(arr_2D)
# print("Dimensions:", arr_2D.ndim)

# print("3D Array:")
# print(arr_3D)
# print("Dimensions:", arr_3D.ndim)

# print("4D Array:")
# print(arr_4D)
# print("Dimensions:", arr_4D.ndim)

# #Task 45

# arr1 = np.array([10, 20, 30])
# arr2 = np.array([40, 50, 60])

# result = np.concatenate((arr1, arr2))

# print("First Array:", arr1)
# print("Second Array:", arr2)
# print("Combined Array:", result)

# #Task 46

# arr1 = np.array([
# [1, 2, 3],
# [4, 5, 6]
# ])
# arr2 = np.array([
# [7, 8, 9],
# [10, 11, 12]
# ])
# result = np.concatenate((arr1, arr2), axis=0)
# print(result)

# #Task 47

# arr1 = np.array([
# [1, 2, 3],
# [4, 5, 6]
# ])
# arr2 = np.array([
# [7, 8, 9],
# [10, 11, 12]
# ])
# result=np.concatenate((arr1,arr2),axis=1)
# print("Result is:",result,"Shape:",result.shape)

# #Task 48
# branch1 = np.array([
# [10000, 15000, 20000],
# [12000, 16000, 22000]
# ])
# branch2 = np.array([
# [18000, 20000, 25000],
# [19000, 23000, 28000]
# ])
# result=np.concatenate((branch1,branch2),axis=0)
# print("Result After Concatenation:",result)
# row=np.concatenate((branch1,branch2),axis=0)
# print("concatenation array row-wise:",row)
# print("row-wise Shape:",row.shape)
# column=np.concatenate((branch1,branch2),axis=1)
# print("concatenation array row-wise:",column)
# print("column-wise Shape:",column.shape)


#Task 49
class_A = np.array([
[75, 80, 85],
[65, 70, 75]
])
class_B = np.array([
[85, 90, 95],
[70, 75, 80]
])
r=np.concatenate((class_A,class_B),axis=0)
print("Combined Marks:",r)
print("combine arrays using axis=0:",r)
print("Shape:",r.shape)
print("dimension:",r.ndim)
print("1st Student in Combined Array:",r[0])

#Task 50

hr_salary = np.array([
    [15000, 20000, 25000],
    [18000, 22000, 27000]
])

it_salary = np.array([
    [30000, 35000, 40000],
    [32000, 38000, 45000]
])

print("HR Department:", hr_salary)
print("IT Department:", it_salary)

# Concatenate row-wise
final_salary = np.concatenate((hr_salary, it_salary), axis=0)

print("Combined Array:", final_salary)
print("Shape:", final_salary.shape)
print("Dimensions:", final_salary.ndim)

# Increase salaries by 2000
up_it = it_salary + 2000
print("Updated IT Salary:", up_it)

up_hr = hr_salary + 2000
print("Updated HR Salary:", up_hr)

# Select IT department salaries
print("IT Salaries:", final_salary[2:4, :])

# Reshape HR salary into 3D
hr_3D = hr_salary.reshape(1, 2, 3)
print("3D Array:", hr_3D)

# Display data type
print("Data type of Final Salary:", final_salary.dtype)


