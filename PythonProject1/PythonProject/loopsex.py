"""
for x in sequence:
statement
"""
sequence = "raksha"
i=0
for x in sequence:
    print("The character preset at {},index - {}".format(i,x))

i=i+1
for x in range(10):#0-n-1:0 to 9
    print("way2automation", x)
    print(x)
    for x in range(2,30,3):
        print(x)
        n= int(input("Enter the number:"))

        for x in range(1,20):
            print(n,"*",x,"=",n*x)

        List=eval(input("enter the numbers for addition:"))

        sum=0
        for x in List:
            sum =sum+x
            print("The sum is:",sum)


        string = "my name is raksha"
        s=string.split(" ")
        for x in s:
            print(x)
