#TASK1
from itertools import count


t = (10, 20, 30, 40, 50)

#TASK2
print(t[0])
print(t[4])
print("TASK3&4")
# print(len(t))
print(t.count(10))
print(t.count(40))
#TASK5
r=list(t)
print(r)
print(sum(r))
#TASK6
maxi=max(t)
mini=min(t)
print("Maximum is:",maxi)
print("Minimum is:",mini)
#TASK7
g=sum(t)
print("Total is:",g)
#TASK8
if 30 in t:
    print("30 is present in the tuple")
else:
    print("30 is not present in the tuple")
#TASK9
l=(102,20,30,405,60)
a,b,c,d,e=l
print("a is:",a)
print("b is:",b)
print("c is:",c)
print("d is:",d)
print("e is:",e)
#TASK10
my_tuple = (10, 20, (30, 40, 50), 60, 70)
print(my_tuple[2][1])
print(my_tuple[2][0])
t = (10, 20, (30, 40, 50), 60)

temp = list(t[2])

temp.insert(2, 45)

t = (t[0], t[1], tuple(temp), t[3])

print(t)

