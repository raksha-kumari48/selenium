# we define a tuple
programminglanguage = (2021,"c#","java","python",True,False)

tuple_length = len(programminglanguage)

# For loop-approach
for i in range(0,tuple_length):
    print(programminglanguage[i])

print("*********************")
#2nd Approach
for data in programminglanguage:
    print(data)
