
#Reading data from the file
#obj = open("C:/Users/raksh/Documents/abc.txt",'r')
#Read all data from the file
#print(obj.read())

#Read 1 line from the file
#print(obj.readline())
#print(obj.readline())

#read only few line of characters
#print(obj.read(8))

#read all characters from file and display 1 by 1
#for i in obj.read():
    #print(i)

#Read all data from file line by line
#s=obj.readline()
#while(s):
    #print(s)
    #s=obj.readline()


#Write the data from the file
obj = open("C:/Users/raksh/Documents/abc1.txt",'w')
obj.write("Hey, My name is bandar")
obj.close()

#write data from the file
#obj = open("C:/Users/raksh/Documents/abc1.txt",'a')
#obj.write("hey,my name is raksha")
#obj.close()

#Reading data from the file
obj = open("C:/Users/raksh/Documents/abc.txt",'r')
print(obj.tell())

#obj.readline()
#print(obj.tell())
#obj.readline()
#print(obj.tell())
#obj.readline()
obj.seek(5)
print(obj.tell())



































