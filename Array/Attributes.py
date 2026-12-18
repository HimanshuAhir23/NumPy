import numpy as np

a1=np.arange(1,10)
a2=a1.reshape(3,3)



#attributes 
print(a2.ndim)
print(a2.shape)
print(a2.size)
print(a2.itemsize)
print(a2.dtype)