from numpy.random import PCG64 as pcg
from numpy.random import Generator as gen

arrpy=gen(pcg(seed=100))
arrpy=arrpy.normal(size=(3,3))
print(arrpy)
arrpy=gen(pcg(seed=200))
arrpy=arrpy.integers(low=1000,high=9999,size=(10,10))
print(arrpy)
arrpy=gen(pcg(seed=200))
arrpy=arrpy.random(size=(5,5))
print(arrpy)
