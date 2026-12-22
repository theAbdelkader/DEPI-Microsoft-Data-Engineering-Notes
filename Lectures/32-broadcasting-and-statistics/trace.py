import numpy as np
a=np.array([[2,4,6],[0,0,0]])
s=a.sum(axis=1,keepdims=True)
ratio=np.full(a.shape, np.nan)
np.divide(a,s,out=ratio,where=s!=0)
print(ratio.round(3))
