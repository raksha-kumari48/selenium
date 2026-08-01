# Advance string operation

data ="Hello This is Testing World"

print(data.replace("World","Python"))
print(data.replace("l","L"))

# Replace "is" from your string :- $$$
print(data.replace("is","$$$").replace("is","$$$"))

print(len(data))
print(len(data.replace(" ","")))


#Find data in a string
print(data.find("This"))
print(data.find("Agile"))

#split string
result=data.split(" ")
print(len(result))
for data in result:
    print(data)









