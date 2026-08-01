#Take a name from user
name =input("please enter your name :- ")

#Take a math marksheet from user
math = input("please enter your math marksheet :- ")
#Take science marksheet from user
science =input("please enter your science marksheet :- ")
#Take aa english marksheet from user
english =input("please enter your english marksheet :- ")

percentage =(int(math)+ int(science)+ int(english))/3


print("user name is"+name+",scored"+ str(percentage)+"% in exam")
