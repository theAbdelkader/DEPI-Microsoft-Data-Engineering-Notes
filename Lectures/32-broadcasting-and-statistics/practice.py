import numpy as np
a = np.array([[10,20],[30,40]])
f = np.array([1.0,0.5])
print('columns', a*f)
print('rows', a*f[:,None])
assert (a*f[:,None]).tolist()==[[10,20],[15,20]]
