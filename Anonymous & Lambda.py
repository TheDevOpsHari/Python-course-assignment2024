# x=lambda a: a+10
# print(x(5))
# x=lambda a, b: a * b
# print(x(5,6))
# x=lambda a, b, c: a+b+c
# print(x(5,6,2))
# Partial Functions ///
# from functools import partial
# def f(a,b,c,x):
#     return 1000*a+100*b+10*c+x
# g=partial(f,3,1,4)
# print(g(5))
# def add(a,b,c):
#     return 100*a+10*b+c
# add_part= partial(add,c=2, b=1)
# print(add_part(3))
# def my_function(x):
#     return 5 * x
# print(my_function(3))
# print(my_function(5))
from functools import *
def add(a,b,c):
    return 100 * a + 10 * b + c
add_part= partial (add, c=2, b=1)
print(add_part(3))