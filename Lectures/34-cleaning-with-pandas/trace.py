import pandas as pd
df = pd.DataFrame({'id':[' A','B','A'],'version':[1,1,2],'amt':[10,30,12]})
df['id']=df.id.str.strip()
print(df.duplicated('id',keep=False).tolist())
print(df.sort_values('version').drop_duplicates('id',keep='last').to_string(index=False))
