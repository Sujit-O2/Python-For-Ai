import requests as rs
resp=rs.get("https://github.com/Sujit-O2")
print(resp.status_code)
suj="i live in  india"
suj= suj.replace("i","We")
print(suj)


