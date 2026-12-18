import numpy as np


#creating array using datatype 
a1=np.array(
    [1,2,3,4,5,6,7,8],
    dtype=float
    )
print(type(a1))
print(a1)

#creating array using range
a2=np.arange(1,11,dtype=float)
print(a2)

a3=a1.reshape(2,4)
print(a3)