#Define a new list
helloworld = [2026,'java','c#','python',True,False]
helloworld_latest = ['php','Rubby']

final_list = helloworld + helloworld_latest
print(final_list)
print(len(final_list))

# Write Operation on list
# update value on list
helloworld[2]= "c++"
print("******** update list ********")
print(helloworld)

#Insert Value to list
helloworld.insert(2,"PHP LANGUAGE")
print("******** Add value in the list *********")
print(helloworld)

#Delete value from the List
helloworld.remove('java')
print("********** Delete value in the list ********")
print(helloworld)






