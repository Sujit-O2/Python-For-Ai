import os
print(os.getcwd())
data_path='day1/data/sujitind.csv'
if(os.path.exists(data_path)):
    print(f"found : {data_path}")
    with open(data_path,'r') as suji:
        conte=suji.read()
        print(conte);
        
else: print("not found")