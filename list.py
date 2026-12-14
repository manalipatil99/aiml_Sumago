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
list1 = [5, 10, 15, 20, 25, 50, 20]

if 20 in list1:
    r=list1.index(20)
    list1[r]=200
print(list1)
