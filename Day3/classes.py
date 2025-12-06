import os

import dotenv as ev

ev.load_dotenv()
class sujit :
    def __init__(self,name,age=0):
        self.name=name
        self.age=age
ss =sujit("sujit",21)
print(ss.name)
print(ss.age)

key=os.environ.get("API_KEY");
print(key);
  