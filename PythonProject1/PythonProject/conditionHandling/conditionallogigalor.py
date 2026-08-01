#Take a marks from user and check, if number is >100 or < 0, this is invalid marks
#if number is in between 0 - 100 then display valid marks

#conditional or
marks = input("please enter your subject marks: -")
marks = int(marks)

#check condition for>100 or < 0
if(marks>100 or marks<0):
    print("its invalid marks")
else:
    print("marks is valid")