a = " helloo"
b = " Helloo"
if(a==b):
    print("string are same..")
else:
    print("string are not same..")
# case sensitive comparison
a = "raksha"
b = "raksha"
if(a.strip()==b.strip()):
    print("string are same")
else:
    print("string are not same")

# case insensitive comparison
if(a.lower()== b.lower()):
    print("string are same with case insensitive")
else:
    print("string are not same with case insensitive")

