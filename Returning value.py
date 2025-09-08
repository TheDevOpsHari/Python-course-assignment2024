# def fun():
#     str="luiyp\teducation"
#     x=20
#     return str, x;
# str,x=fun()
# print(str)
# print(x)
# def fun():
#     str="luiyp education"
#     x=20
#     return[str,x];
# list=fun()
# print(list)
# def fun():
#     d=dict();
#     d['str']="luiypeducation"
#     d['x']=20
#     return d
# d=fun()
# print(d)
def get_values():
    yield 42
    yield 'hello'
    yield[1,2,3]
result=get_values()
print(next(result))
print(next(result))
print(next(result))