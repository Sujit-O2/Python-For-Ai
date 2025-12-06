from array import * 

arr1=array('i',[33,33,44,55,66])  # noqa: F405
print(type(arr1))
print((arr1))
print("ss")
print(arr1.buffer_info())
for n in arr1:
    print(n)
arr2=arr1
arr3=array('i',arr1.tolist())
arr4=array(arr2.typecode,(n for n in arr1))
print(arr1.buffer_info())
print(arr2.buffer_info())
print(arr3.buffer_info())