import pandas as pd,sys
sys.path.append("")
from day1.hello import *

data = pd.read_csv("day1/data/sujitind.csv")
print(data)

data.to_excel("sujit.xlsx", index=False)
data.to_html("sq.html")
