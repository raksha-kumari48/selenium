#take a number from user
#check if number is +ve and multiple of 2, then print even number
#if number is +ve and multiple of 2, then print odd number

#Taking input
num =input("please enter your number :-")
num =int(num)

if (num >= 0) and (num % 2 == 0):
    print("This is positive Even number")
elif (num >= 0) and (num % 2 == 1):
    print("This is positive odd number")

