# thiset={"apple","banana","cherry","apple",True,False,1,0}
# print(thiset)
# print(type(thiset))
# print(len(thiset))
# thiset=set(("apple","banana","cherry"))
# print(thiset)
# # @ ACCESS ITEM
# thiset={"apple","banana","cherry"}
# for x in thiset:
#     print(x)
# thiset={"apple","banana","cherry"}
# print("banana" in thiset)
# @ ADD ITME//
# thiset={"apple","banana","cherry"}
# thiset.add("orange")
# thiset.add("red")
# print(thiset)
# tropical={"pineapple","mango","papaya"}
# thiset.update(tropical)
# print(thiset)
# @ ANY ITERABLE//
# thiset={"apple","banana","cherry"}
# mylist=["kiwi","orange"]
# thiset.update(mylist)
# print(thiset)
# @ REMOVE ITEM//
# thiset={"apple","banana","cherry"}
# thiset.remove("banana")
# print(thiset)
# thiset.discard("banana")
# print(thiset)
# thiset={"apple","banana","cherry"}
# x=thiset.pop()
# print(x)
# print(thiset)
# thiset={"apple","banana","cherry"}
# thiset.clear()
# print(thiset)
# thiset={"apple","banana","cherry"}
# for x in thiset:
#     print(x)
# @ JOIN TWO SETS//
set1={"a","b","c"}
set2={1,2,3}
set3=set1.union(set2)
print(set3)
set1={"a","b","c"}
set2={1,2,3}
set1.update(set2)
print(set1)
x={"apple","banana","cherry"}
y={"google","microsoft","apple"}
x.intersection_update(y)
print(x)
x={"apple","banana","cherry"}
y={"google","microsoft","apple"}
z=x.intersection(y)
print(z)
x={"apple","banana","cherry"}
y={"google","microsoft","apple"}
x.symmetric_difference_update(y)
print(x)
x={"apple","banana","cherry"}
y={"google","microsoft","apple"}
z=x.symmetric_difference(y)
print(z)
x={"apple","banana","cherry",True}
y={"google",1,"apple",2}
z=x.symmetric_difference(y)
print(z)



