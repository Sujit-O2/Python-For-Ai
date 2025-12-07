from numpy.random import Generator as gen
from numpy.random import PCG64 as pcg
 
arr2=gen(pcg(seed=200))
arr2=arr2.integers(low=10,high=20,size=(4,4))
print(arr2)
print(arr2[0,1])
print(arr2[1:2,2:4])

