import matplotlib.pyplot as plt
import numpy as np
# xpoints=np.array([0,6])
# ypoints=np.array([0,250])
# # plt.plot(xpoint,ypoint)
# plt.plot(xpoints,ypoints,'o')
# plt.show()
#
# xpoints=np.array([1,2,6,8])
# ypoints=np.array([3,8,1,10])
# plt.plot(xpoints,ypoints)
# plt.show()

# ypoints=np.array([3,8,1,10,5,7])
# plt.plot(ypoints)
# plt.show()

# x=np.array([0,1,2,3])
# y=np.array([3,8,1,10])
# plt.subplot(1,2,1)
# plt.subplot(2,1,1)
# plt.plot(x,y)
# x=np.array([0,1,2,3])
# y=np.array([10,20,30,40])
# # plt.subplot(1,2,2)
# plt.subplot(2,1,2)
# plt.plot(x,y)
# plt.show()

# Title ** /////
# x=np.array([0,1,2,3])
# y=np.array([3,8,1,10])
# plt.plot(x,y)
# plt.title("SALES")
# x=np.array([10,20,30,40])
# plt.subplot(1,2,2)
# plt.plot(x,y)
# plt.title("  INCOME")
# plt.show()

# Super Title ** ////
# x=np.array([0,1,2,3])
# y=np.array([3,8,1,10])
# plt.plot(x,y)
# plt.title("SALES")
# x=np.array([0,1,2,3])
# y=np.array([10,20,30,40])
# plt.subplot(1,2,2)
# plt.plot(x,y)
# plt.title("INCOME")
# plt.suptitle("MY SHOP")
# plt.show()


# Matplotlib Line ** /////
# ypoints=-np.array([3,8,1,10])
# # plt.plot(ypoints,linestyle='dotted')
# plt.plot(ypoints,linestyle='dashed')
# plt.show()

# ypoints=-np.array([3,8,1,10])
# plt.plot(ypoints,ls=':')
# plt.plot(ypoints,ls='-')
# plt.plot(ypoints,ls='--')
# plt.plot(ypoints,ls='-.')
# plt.show()

# Line Color ** /////
# ypoints=-np.array([3,8,1,10])
# # plt.plot(ypoints,color='r')
# # plt.plot(ypoints,c='#5DFA22')
# plt.plot(ypoints,c='hotpink')
# plt.show()

# ypoints=np.array([3,8,1,10])
# plt.plot(ypoints,linewidth='20.5')
# plt.show()

# y1=np.array([3,8,1,10])
# y2=np.array([6,2,7,11])
# plt.plot(y1)
# plt.plot(y2)
# plt.show()

# Matplotlib Bar Plot ** /////
# x=np.array(["A","B","C","D"])
# y=np.array([3,8,1,10])
# plt.bar(x,y)
# plt.show()


# x=np.array(["A","B","C","D"])
# y=np.array([3,8,1,10])
# plt.barh(x,y)
# plt.show()

# x=np.array(["A","B","C","D"])
# y=np.array([3,8,1,10])
# plt.bar(x,y,color="red")
# plt.show()


# x=np.array(["A","B","C","D"])
# y=np.array([3,8,1,10])
# plt.bar(x,y,color="#4CAF50")
# plt.show()


# x=np.array(["A","B","C","D"])
# y=np.array([3,8,1,10])
# plt.bar(x,y,width=0.1)
# plt.show()



# x=np.array(["A","B","C","D"])
# y=np.array([3,8,1,10])
# plt.barh(x,y,height=0.1)
# plt.show()

# Matplotlib Histograms ** /////
# x=np.random.normal(170,10,250)
# plt.hist(x)
# plt.show()


# x=np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
# y=np.array([99,86,87,88,111,86,103,87,94,78,77,85,86])
# plt.scatter(x,y)
# x=np.array([2,7,8,15,8,7,2,17,9,4,11,12,9,6,9])
# y=np.array([100,105,84,105,90,99,90,95,94,100,79,112,91,80,85])
# plt.scatter(x,y)
# plt.show()


# x=np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
# y=np.array([99,86,87,88,111,86,103,87,94,78,77,85,86])
# plt.scatter(x,y,color='hotpink')
# x=np.array([2,7,8,15,8,7,2,17,9,4,11,12,9,6,9])
# y=np.array([100,105,84,105,90,99,90,95,94,100,79,112,91,80,85])
# plt.scatter(x,y,color='#88c999')
# plt.show()


# x=np.array([5,7,8,7,2,17,2,9,4,11,12,9])
# y=np.array([99,86,87,88,111,86,103,87,94,78,77,85])
# color=np.array(["red","green","blue","yellow","black","orange","purple","beige","brown","gray","cyan","magenta"])
# plt.scatter(x,y,c=color)
# plt.show()


# x=np.array([5,7,8,7,2,17,2,9,4,11,12,9])
# y=np.array([99,86,87,88,111,86,103,87,94,78,77,85])
# color=np.array([0,10,20,30,40,45,50,55,60,70,80,90])
# plt.scatter(x,y,c=color,cmap='viridis')
# plt.show()

# x=np.array([5,7,8,7,2,17,2,9,4,11,12,9])
# y=np.array([99,86,87,88,111,86,103,87,94,78,77,85])
# color=np.array([0,10,20,30,40,45,50,55,60,70,80,90])
# plt.scatter(x,y,c=color,cmap='Accent')
# plt.colorbar()
# plt.show()


# x=np.array([5,7,8,7,2,17,2,9,4,11,12,9])
# y=np.array([99,86,87,88,111,86,103,87,94,78,77,85])
# color=np.array([0,10,20,30,40,45,50,55,60,70,80,90])
# plt.scatter(x,y,c=color,cmap='Wistia')
# plt.colorbar()
# plt.show()


# x=np.array([5,7,8,7,2,17,2,9,4,11,12,9])
# y=np.array([99,86,87,88,111,86,103,87,94,78,77,85])
# color=np.array([0,10,20,30,40,45,50,55,60,70,80,90])
# plt.scatter(x,y,c=color,cmap='Dark2')
# plt.colorbar()
# plt.show()

# x=np.array([5,7,8,7,2,17,2,9,4,11,12,9])
# y=np.array([99,86,87,88,111,86,103,87,94,78,77,85])
# color=np.array([0,10,20,30,40,45,50,55,60,70,80,90])
# plt.scatter(x,y,c=color,cmap='copper')
# plt.colorbar()
# plt.show()

# Size Of The Dots ** /////
# x=np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
# y=np.array([99,86,87,88,111,86,103,87,94,78,77,85,86])
# sizes=np.array([20,50,100,200,500,1000,60,80,10,300,600,800,75])
# plt.scatter(x,y,s=sizes)
# plt.show()