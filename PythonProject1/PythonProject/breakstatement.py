""""
break - it is use to the current loop and the other code
"""

for i in range(10):
    if i==7:
        print("Executing break at",i)
        break
    print("printing the value as",i)

    print("outside the for loop")

"""
  continue statement- it is used to skip the current Iteration 
    and continue with the next Iteration
"""
print("-----printing odd numbers----")

for i in range(10):
    if i%2 ==0:
        print("Even number is:",i)
        break
    print("Odd number is:",i)



print("-------")


for i in range(10):
    if i==7:
        print(i)
        break
    elif  i==5:
          continue
    print(i)
"""
else block within the loops
"""
print("----else block---")

cart = [10,20,30,40,50,300,560]

for item in cart:
    if item>500:
        print("This item is not allowed")
        break
    print(item)
else:
    print("All item is successfully processed..")




print("----else block----")


cart =[10,20,670,30,40,550]
for item in cart:
    if item>600:
        print("This item is not allowed")
        continue
else:
    print("All item is successfully processed..")












