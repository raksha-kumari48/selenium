"""
Data types
1.list
2.tuple
3.dictionary
"""
"""
list-data types
1. it is just a consecutive of related items/words
2. represents a group of value as a single entity,order is very important
3.it allows duplicates values as well.
4. it is represented as a square bracket[].
5. values are seprated by commas 
"""
a= []#empty list
b=[1,3,4,"raksha",True ,3+2j,"raksha"]
print(type(b))
print(b)

"""
1. order is preserved
"""
print(b[3])

"""
2.List allows duplicate

"""
print(b[6])

"""
3. list is mutable in nature

"""
b.append ("corry")
print(b)

emp =["Raksha",102,"india"]
dep1 =["It",10]
dep2 =["elec",11]



print(f"Name is {emp[0]}, Department is {emp[1]} and country is {emp[2]}")

"""
list slicing
"""
c =[0,1,2,3,4,5,6,]

print(c[0:]) #  0,1,2,3,4,5,6
print(c[:]) # 0,1,2,3,4,5,6
print(c[2:4]) #2,3
print(c[:4]) # 0,1,2,3,

"""
updating list value
"""
d =[1,2,3,4,5,6,]

print(d)
d[3]=7
print(d)

d[1:4]= ["Raksha","corry",10]
print(d)

del d[4]
print(d)

c =["a","b","c","d","e"]
print(c)
c .sort()
print(c)
c.sort(reverse=True)
print(c)
"""
List operation:
1.Repetition operation
2.concatenation operation
3.Membership operation
4.Iterations
5.Length function
"""
r1 =[1,2,3,"Raksha",True]
r1 = r1*2
#print(r1*2)

r2 =[5,6,7,"corry",False]

print(r1+r2)

print("Raksha" in r1)
print("corry"not in r2)

name = "Raksha"
print("a" in name)
print("a" not in name)

for i in r1:
    print(i)

for i in range(3):
    print("Hello")


i=1
while i<=3:
    print(i)
    i+=1

print(len(r1))

r3 =[1,2,3,4,5,6,7,8,9]
print(max(r3))
print(min(r3))

name = "Raksha"
print(len(name))

numbers =[2,4,5,6,7,8,]
print(len(numbers))



string = "Raksha"
print(list(string))







