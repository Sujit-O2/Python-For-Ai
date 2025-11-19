import sys,pandas as pd,os;


sys.path.append("")
from DAy2.helper import avgTemp
data=pd.read_csv("day1/data/sujitind.csv")
print(data);
total1=[]
for ind,row in data.iterrows():
    total=avgTemp(row["max temp"],row["min temp"])
    total1.append({"date":row['date'],"avg":total})
print(total1)
data=pd.DataFrame({
    "date":[item['date'] for item in total1],
    "avg":[itm['avg'] for itm in total1]
})
print(data)
data.to_csv("day1/data/suji.csn",index=False)

    
    
