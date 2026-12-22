import pandas as pd
df = pd.DataFrame({'id':[101,102,105]},index=[0,1,4])
print(df.iloc[2]['id'])
print(df.loc[4,'id'])
print(2 in df.index)
