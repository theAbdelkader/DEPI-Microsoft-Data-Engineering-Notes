import numpy as np
a = np.array([[10,20],[30,40]])
print(a.shape, a.dtype)
print(a.sum(axis=0), a.sum(axis=1))
assert a.sum(axis=1).tolist()==[30,70]
