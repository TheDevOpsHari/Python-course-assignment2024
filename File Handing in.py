# file=open('luiyp.txt','r')
# for each in file:
#     print(each)

# file=open('luiyp.txt','r')
# print(file.read())


# file=open('luiyp.txt','r')
# print(file.read(7))

# file=open('geek.txt','w')
# file.write("this is the write command")
# file.write("this will add this line")
# file.close()
# file=open('luiyp.txt','r')
# print(file.read())

# file=open('geek.txt','w')
# file.write("this will add this line")
# file.close()

with open("geek.txt")as file:
    data=file.read()
with open("geek.txt","w")as f:
    f.write("hello world")
    file=open('luiyp.txt','r')
    print(file.read())



