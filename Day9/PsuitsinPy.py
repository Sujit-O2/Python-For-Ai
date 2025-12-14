import psutil
print(psutil.cpu_percent())
print(psutil.virtual_memory())
print(psutil.disk_usage('/'))
for i in psutil.process_iter(['pid','name']):
    print(i.info);