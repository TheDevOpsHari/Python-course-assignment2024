import numpy as np
# arr=np.array([1,2,3,4,5])
# print(arr)
# print((np. __version__))
# # Dimensions in Arrays //// 0=D
# arr=np.array(42)
# print(arr)
# # 1-D Array //
# arr=np.array([1,2,3,4,5,6])
# print(arr)
# # 2-D Array//
# arr=np.array([[1,2,3],[4,5,6]])
# print(arr)
# # 3-D Array//
# arr=np.array([[[1,2,3],[4,5,6],[1,2,3],[4,5,6]]])
# print(arr)
# # Check Number of Dimensions ////
# a=np.array(42)
# b=np.array([1,2,3,4])
# c=np.array([[1,2,3],[4,5,6]])
# d=np.array([[[1,2,3],[4,5,6],[1,2,3],[4,5,6]]])
# print(a.ndim)
# print(b.ndim)
# print(c.ndim)
# print(d.ndim)
# arr=np.array([1,2,3,4],ndmin=12)
# print(arr)
# print('number of dimensions:',arr.ndim)
# a=np.array([5,72,13,100])
# b=np.array([2,5,10,30])
# add_ans=a+b
# print(add_ans)
# add_ans=np.add(a,b)
# print(add_ans)
# c=np.array([1,2,3,4])
# add_ans=a+b+c
# print(add_ans)
# add_ans=np.add(a,b,c)
# print(add_ans)
# Subtraction ///
# a=np.array([5,72,13,100])
# b=np.array([2,5,10,30])
# sub_ans=a-b
# print(sub_ans)
# sub_ans=np.subtract(a,b)
# print(sub_ans)
# # Multipliction ////
# a=np.array([5,75,13,100])
# b=np.array([2,5,10,30])
# mul_ans=a*b
# print(mul_ans)
# mul_ans=np.multiply(a,b)
# print(mul_ans)
# # Division ///
# a=np.array([5,72,13,100])
# b=np.array([2,5,10,30])
# div_ans=a/b
# print(div_ans)
# div_ans=np.divide(a,b)
# print(div_ans)
# mod_ans=np.mod(a,b)
# print(mod_ans)
# rem_ans=np.remainder(a,b)
# print(rem_ans)
# pow_ans=np.power(a,b)
# print(pow_ans)
# mean_a=np.mean(a)
# print(mean_a)
# mean_b=np.average(b)
# print(mean_b)
# sum_a=np.sum(a)
# print(sum_a)
# var_b=np.var(b)
# print(var_b)
# Numpy Array Indexing- /////
# arr=np.array([1,2,3,4])
# print(arr[0])
# arr=np.array([1,2,3,4])
# print(arr[1])
# arr=np.array([1,2,3,4])
# print(arr[2]+arr[3])
# arr=np.array([[1,2,3,4,5],[6,7,8,9,10]])
# print('2nd element on 1st row: ',arr[0,1])
# # d-Dimensions Array- //////
# arr=np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])
# print(arr[0,1,2])
# # Negative Indexing-////
# arr=np.array([[1,2,3,4,5],[6,7,8,9,10]])
# print('last element from 2nd dim: ',arr[1,-1])

# NumPy Array Slicing- //////// **
arr=np.array([1,2,3,4,5,6,7])
print(arr[1:5])
arr=np.array([1,2,3,4,5,6,7])
print(arr[4:])
arr=np.array([1,2,3,4,5,6,7])
print(arr[:4])
arr=np.array([1,2,3,4,5,6,7])
print(arr[-3:-1])
# Slicing 2-D Arrays ////**
arr=np.array([[1,2,3,4,5],[6,7,8,9,10]])
print(arr[0:2,2])



