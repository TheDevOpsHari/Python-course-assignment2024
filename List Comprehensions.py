input_list=[1,2,3,4,5,6,7,7]
output_list=[]
for var in input_list:
    if var%2==0:
        output_list.append(var)
print("output list using for loop:",output_list)

#comprehension
output_list=[var for var in input_list if var%2==0]
print(output_list)
# @ COMPREHENSIONS//
output_list=[]
for var in range(1,10):
    output_list.append(var **2)
print("output list using foor loop:",output_list)
input_list=[1,2,3,4,4,5,6,7,7]
output_list=[]
for var in input_list:
    if var % 2==0:
        output_list.append(var)
print("output list using for loop:",output_list)
output_list=[]
for var in range(1,10):
    output_list.append(var**2)
    print("output list using for loop:",output_list)
output_list=[]
for var in range (1,10):
    output_list.append(var**2)
print("output list using in for loop:",output_list)
output_list=[]
for var in range (1,10):
    output_list.append(var **2)
print("output list using in for loop:",output_list)






