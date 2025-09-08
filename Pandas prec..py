import pandas as pd
# a=[1,7,2]
# myvar=pd.Series(a)
# print(myvar)
# a=[1,7,2]
# myvar=pd.Series(a)
# print(myvar[0])
# a=[1,7,2]
# myvar=pd.Series(a,index=["x","y","z"])
# print(myvar)
# a=[1,7,2]
# myvar=pd.Series(a,index=["x","y","z"])
# print(myvar["y"])
# calories={"day1":420,"day2":380,"day3":390}
# myvar=pd.Series(calories)
# print(myvar)
# calories={"day1":420,"day2":380,"day3":390}
# myvar=pd.Series(calories,index=["day1","day2"])
# print(myvar)
# Data Frames ** ////////
# data={
#     "  calories ":[420,380,390],
#     "  duration ":[50,40,45]
#      }
# myvar=pd.DataFrame(data)
# print(myvar)
#
# df=pd.DataFrame(data)
# print(df.loc[0])
#
# df=pd.DataFrame(data)
# print(df.loc[[0,1]])
# Nmaed Indexes ** //////
data={
    "calories":[420,380,390],
    "duration":[50,40,45]
    }
df=pd.DataFrame(data,index=["day1","day2","day3"])
print(df)

data={
    "calories":[420,380,390],
    "duration ":[50,40,45]
     }
df=pd.DataFrame(data,index=["day1","day2","day3"])
print(df.loc["day2"])