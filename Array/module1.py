import numpy as np

#vector
a1=np.array([1,2,3,4,5,6])
print(type(a1))
print(a1)
print(a1.ndim)

#matrice
a2=np.array([[1,2,3],[4,5,6]])
print(type(a2))
print(a2)
print(a2.ndim)
#tensor
a3=np.array([[[1,2,3],[4,5,6]],[[1,5,9],[7,5,3]]])
print(type(a3))
print(a3)
print(a3.ndim)