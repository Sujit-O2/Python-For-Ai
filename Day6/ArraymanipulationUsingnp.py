import numpy as np
arr=np.array([1,2,3,4,5,6,7,8,90,9,8,7,6,5,4,3,2,1])
print (arr)
res=arr.reshape(9,2)
print(res)
flat=res.flatten()
print(flat)
flat= res.ravel()
print(flat)