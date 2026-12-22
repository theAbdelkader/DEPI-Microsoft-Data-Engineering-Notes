import pandas as pd
sales = pd.DataFrame({'id':[1,2,1],'amount':[120,80,80]})
c = pd.DataFrame({'id':[1],'city':['Cairo']})
j=sales.merge(c,on='id',how='left',indicator=True,validate='many_to_one')
print(j.to_string(index=False))
print(j.groupby('city').amount.sum().sum())
print(j.groupby('city',dropna=False).amount.sum().sum())
