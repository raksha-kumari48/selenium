#python Flow control

""""
1.If statement
2.If else statement
3.If Elif else statement
4. for loops
5. while loops
6. Nested loops
7. Break statement
8. Continue statement
9.Loops with Else block
10.pass statement
"""
"""
1. If statement-if the condition is true yhen the python run the code
present in if block,otherwise it will skip the if block


"""
a= 50
b= 60
if a>b:
    print(a)
    print("A is greater")
else:
    print(b)
    print("B is greater")


    print("inside if block")

marks=int(input("enter marks:"))
section = input("enter the section -")

if marks == 100:
    if section == "A":
        print("Brilliant class")
    grade="A+"
    print(grade)
elif 80 < marks<100:
    print("B")
elif 60 < marks<80:
    print("C")
else:
    print("student is failed")


