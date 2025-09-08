class myclass:
    x=5
print(myclass)
p1=myclass()
print(p1.x)
class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
p1=person("john",36)
print(p1.name)
print(p1.age)
# The__Str__()Function ///
class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def __str__(self):
        return f"{self.name}({self.age})"
p1=person("john",36)
print(p1)
# Object Methods ///
class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def myfunc(self):
        print("hello my name is "+self.name)
p1=person("john",36)
p1.myfunc()
# The Self Parameter ////
class person:
    def __init__(mysillyobject,name,age):
        mysillyobject.name=name
    def myfunc(abc):
        print("hello my name is "+abc.name)
p1=person("john",36)
p1.myfunc()
# Modify Object Properties ////
# set tha age of p1 to 40: //
class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def myfunc(self):
        print("hello my name is "+self.name)
p1=person("john",36)
p1.age=40
print(p1.age)
# Delete Object Properties ////
class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def myfunc(self):
        print("hello my  name is "+self.name)
    p1=person("john",36)
    del p1.age
    print(p1.age)
# Delete Object ////
class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def myfunc(self):
        print("hello my name is "+self.name)
p1=person("john",36)
del p1
print(p1)




