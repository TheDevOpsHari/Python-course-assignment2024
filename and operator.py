a=(int)(input("enter the value for a"))
b=(int)(input("enter the value for b"))
c=(int)(input("enter the value for c"))
d=(int)(input("enter the value for d"))

if a>b and a>c and a>d:
    print("A is greatest")
elif b>a and b>c and b>d:
    print("B is greatest")
elif c>a and c>b and c>d:
    print("C is greatest")
elif a==b and b==c and c==d:
    print("All are equal")
else:
    print("D is greatest")
    print("")
