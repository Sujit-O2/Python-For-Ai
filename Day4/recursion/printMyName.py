import sys
from time import sleep

# sys.setrecursionlimit(111111)
cnt=1
def sujit():
    global cnt
    print(f"Sujit Swain{cnt}")
    cnt+=1
    sleep(.02)
    sujit()
    
sujit()
print(sys.getrecursionlimit())