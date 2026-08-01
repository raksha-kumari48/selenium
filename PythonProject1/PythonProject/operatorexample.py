a=30
b=40
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b)
print(a**b)
print(a//b)

""""
2.comparison operator
a.greater than(>)
b.greater than equal than(>=)
less than(<)
less than equal than(<=)

"""
a=20
b=30
print(a>b)
print(a>=b)
print(a<b)
print(a<=b)

s1="cat"
s2="dog"
print("--------")
print(s1>s2)
print(s1>=s2)
print(s1<s2)
print(s1<=s2)

print(ord("c"))
print(ord("d"))

print('apple'>'apple')
print('apple'>='apple')
print('apple'<='apple')
print('apple'<='apple')

#relational operator
print(10<20<30<40)
"""
3. Equality operator
a. Equal to (==)
b. NOt equal to(!=)

"""
print("-------Equality Operator")
a=10
b=20
print(a==b)
print(a!=b)

print("---------")
print(1==True)
print(0==True)
print(0==False)
print(10==10.0)
print("Way2Automation"=="Way2Automation")

"""
4.Logical operator
print("-------Logical operator-----")
print(True and True)
print(1 and 0)

"""
"""
a. if the value x, evaluates t0 False,then the result is the value x
b. if the value x, evaluates to True, then the result  is the value y
"""

print(10 and 20)
print(0 and 10)


print(10 or 20)
print(0 or 10)

# username = input("Enter the username:")
# password = input("Enter the password:")
#
# if username=="way2automation" or password=="test":
#     print("valid user")
# else:
#     print("invalid user")
#
print(not True)
print(not False)

a=10

print(not a==10)


print("-----Bitwise &---")
print(bin(16))
print(bin(18))
print(16 & 18)

print(16 | 18)

print(16^18)
print(0b00010)
print(~(-4))

"""
6. shift operator

a.lift shift(<<)
b. right shift(>>)

"""
print(bin(10))
print(0b101000)
print(10<<2)
print(bin(2))
print(10>>2)
""""
7. Assignment operator
=,+=,-=,*= etc
"""
print('--------Assignment operator-------')

x=20
print(x)
x+=10 #=x+10;x=20+10
print(x)
x*=10
print(x)
x-=10
print(x)

#python does not support Increment/Decrement operator
#print(x++)
"""
8. Ternary operators
It is a conditional operator
there is no specific keyword for Ternary operator
var=First value of condition Else second value
"""
a=50
b=20
c=30 if a>b else 40
print(c)

a=int(input("enter a ="))
b=int(input("enter b ="))
min = a if a<b else  b
print(min)
"""" 
9.Identity operators
1. is 
2. is not
a is not b, rturn true only when two reference var are pointing to the same object
"""
a=10
b=10
print(a is b)
print(a is not b)
""""
10.membership operators
1.in
2. not in
"""
a=(10,20,30,55,"abcd")
print(10 in a)#true
print(10 not in a)#false
print(21 not in a)#true
print(22 in a)#false












