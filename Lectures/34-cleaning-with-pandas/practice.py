import pandas as pd
raw = pd.Series(['15','bad',' ','0']).str.strip()
values = pd.to_numeric(raw, errors='coerce')
print(pd.DataFrame({'raw':raw,'value':values,'invalid':values.isna() & raw.ne('')}))
assert values.dropna().tolist()==[15,0]
