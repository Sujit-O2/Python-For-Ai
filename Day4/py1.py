a=[1,2,12,3,4,5,5,6,7,8,9,9,9,9,9,9,7,7,7,7]
a.append(12)
print(a)
a.sort()
print(a)
#match in py
num=3
match num:
    case 1:
        print("one")
    case 2:
        print("two")
    case 3:
        print("three")
    case 4:
        print("four")
    case _:
        print("not in 1 to 4")

