from functools import reduce
nums=[1,2,3,4,5,6,7,8,9,1,2,1,2,1,21,2]



evens=list(filter(lambda x:x%2==0,nums))
print(list(evens))



doubl=list(map(lambda x: x*x,evens))
print(doubl)


sum =reduce(lambda x,y:x+y,doubl)
print(sum)

a=[1,2,3,4,5,4,3,2]
cube=list(map(lambda x:x*x*x,a))
sum=reduce(lambda x,y:x+y,cube)
print(sum)