import numpy as np

a=np.arange(1,10,dtype=float).reshape(3,3)
print(a)

print(np.var(a))

#np.max(a)
#np.min(a)
#np.min(a,axis=0) > col wise min value in array
#np.min(a,axis=1) > row wise min value in array
#np.mean()> calculates the mean value in the array
#np.mean(a,axis=0) > MEAN(AVG) value col wise 
#np.median() > returns the middle value
#np.std()
#np.rav()
#np.exp()
#np.log()
#np.floor()
#np.round()
#np.ciel()