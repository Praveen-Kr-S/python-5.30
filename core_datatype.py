#core data type
'''
a = 10
print(a)
a = 20
print(a)
a = 30
print(a)
'''

#List -> []
#                                   -2  -1
a = [10,20,30,"hi",20,30,[1,2],True,55.7,7+3j]
#    0, 1 , 2
print(a)
print(type(a))
#List Indexing
print(a[1])
print(a[-1])
print(a[::-1])
#List slicing
#varible[start index:end Index(n-1)]
print(a[1:5])
print(a[-5:-1])
print(a[-5:])
#build in function
#list_data_variable.build-in_function
#add
a.append([5,6])
print(a)
a.insert(1,"Kasi")
print(a)
l = ["java","python","Django"]
a.extend(l)
print(a)
#remove
a.remove("java")
print(a)
a.pop()
print(a)
a.pop(10)
print(a)
#a.clear()
#print(a)

#gentric
b = a.copy()
print("b :",b)
print(b.count(30))
print(a.index('hi'))

a.reverse()
print(a)

s = [44,67,22,33,12,87,2]
print(s)
s.sort()
print(s)
s.sort(reverse=True)
print(s)



#tasks

l = [2,3,4,2,2,"",67,1]
n = []
for i in l:
    """
    if i not in n:
        n.append(i)
    """
    if i != "":
        n.append(i)

print(n)






