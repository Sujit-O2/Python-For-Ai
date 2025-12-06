def squre(x):
    return x * x
def cube(x):
    return x * x * x
def operate(x,operation):
    for i in x:
        print(operation(i))
    

value=[1,2,3,4,5,6,7,7,8,9,9]
ret=operate(value,squre)
rqet=operate(value,cube)
print(ret)
print(rqet)
