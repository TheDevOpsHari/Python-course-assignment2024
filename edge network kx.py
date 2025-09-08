import networkx
import matplotlib.pyplot as mp
# G=networkx.Graph()
# G.add_node(1)
# G.add_node(2)
# G.add_node(3)
# G.add_node(4)
# G.add_node(7)
# G.add_node(9)
# G.add_edge(1,2)
# G.add_edge(3,1)
# G.add_edge(2,4)
# G.add_edge(4,1)
# G.add_edge(9,1)
# G.add_edge(1,7)
# G.add_edge(2,9)
# node_list=G.nodes()
# print("#1")
# print(node_list)
# edge_list=G.edges()
# print("#2")
# print(edge_list)
# n=G.number_of_nodes()
# print("#5")
# print(n)
# d=G.degree(2)
# print("#7")
# print(d)
# neighbor_list=(list)(G.neighbors(2))
# print("#8")
# print(neighbor_list)
# networkx.draw(G,with_labels=True)
# mp.show()

# Errors and Exceptions in Python
# amount=10000
# if(amount>2999)
#     print("you are eligible to purchase dsa self paced")
# marks = 10000
# a=marks/0
# print(a)
# try:
#     amount=1999
#     if amount<2999:
#         raise ValueError("please add money in your account")
#     else:
#         print("you are eligible to purchase DSA self paced course")
# except ValueError as e:
#     print(e)


try:
    print("code start")
    print(1/0)
except:
    print("an error eccurs")
finally:
    print("luiypeducation")










