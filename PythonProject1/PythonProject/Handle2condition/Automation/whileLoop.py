i=1
while(i<=10):
    print(i)
    i=i+1
#while loop with increment
i=1
while(i<=10):
    print(i)
    i+=1  #i=i+1

number=input("please enter your number :-")

i=1
while(i<=10):
    print(int(number)*i)
    i +=1


#while loop with decrement
i=10
while(i>=1):
    print(i)
    i-=1

number=input("please enter your number:-")

i=10
while(i>=1):
    print(int(number)*i)
    i -= 2


#break loop statement
for i in range(1,11):

    if(1==5):
        break
        print(i)

number=input("please enter your number:-")
for i in range(1,11):
    if(int(number)*i==60):
        break
    print(int(number)*i)


#continue statement

number=input("please enter your number:-")
for i in range(1,11):
    if(int(number)*i%10==0):
        continue
    print(int(number)*i)


#else statement

for i in range(1,11):
    print(i)
else:

    print("loop is ended")

