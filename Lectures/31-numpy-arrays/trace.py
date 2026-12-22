import numpy as np
a = np.arange(1,7).reshape(2,3)
print(a)
print(a[:,0].shape,a[:,0:1].shape)
print(a.T)
print(a.reshape(3,2))
