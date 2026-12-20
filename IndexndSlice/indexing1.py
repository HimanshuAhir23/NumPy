import numpy as np

a1=np.arange(1,10)
a2=np.arange(1,10).reshape(3,3)
a3=np.arange(1,13).reshape(2,2,3)
'''[1 2 3 4 5 6 7 8 9]

[[1 2 3]
 [4 5 6]
 [7 8 9]]

[[[ 1  2  3]
  [ 4  5  6]]

 [[ 7  8  9]
  [10 11 12]]]
'''# start:stop:skip
print(a1[4])#5
print(a2[2,1])#8
print(a2[2,0])#7
print(a2[1,2])#6
print(a3[1,0,2])#9
print(a3[0,1,2])#6

