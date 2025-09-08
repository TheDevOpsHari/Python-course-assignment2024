import pandas as pd
df=pd.read_csv('student.csv')
# print(df.to_string())
# print(df)
# print(pd.options.display.max_rows)
# pd.options.display.max_rows=9999
# print(pd.options.display.max_rows)
# print(df.head())
# print(df.tail())
# print(df.info)
# print(df.shape)
# newdf=df.melt()
# print(newdf)
# print(df.columns)
# newdf=df.isnull()
# print(newdf)
# newdf=df.dropna()
# print(newdf)

#Data Frame Mean() ** ////
# data=[[1,1,2],[6,4,2],[4,2,1],[4,2,3]]
# df=pd.DataFrame(data)
# print(df.mean())

# data=[[10,18,11],[13,15,8],[9,20,3]]
# df=pd.DataFrame(data)
# print(df.sum())

# data=[[10,18,11],[13,15,8],[9,20,3]]
# df=pd.DataFrame(data)
# print(df.describe())

#Data Frame value_count() ** ///////
# sr=pd.Series(['new york','chicago','toronto','lisbon','rio','chicago','lisbon'])
# print(sr.value_counts())

# #Data Frame corr()
# data={
#     "duration":[50,40,45],
#     "pulse":[109,117,110],
#     "calories":[409.1,479.5,340.8]
#     }
# df=pd.DataFrame(data)
# print(df.corr())

#Data Frame loc property ** \\\\\\\\
# data=[[50,True],[40,False],[30,False]]
# label_rows=["sally","marry","john"]
# label_cols=["age","qualified"]
# df=pd.DataFrame(data,label_rows,label_cols)
# print(df.loc["marry","age"])
# print(df.loc["sally","age"])
# print(df.loc["john","age"])
#
# df=pd.DataFrame(data)
# print(df.corr())

data=[[50,True],[40,False],[30,False]]
df=pd.DataFrame(data)
print(df.iloc[1,0])
print(df.iloc[2,0])
print(df.iloc[0,1])