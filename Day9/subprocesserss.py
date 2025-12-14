import subprocess as ps
import time
ps.call(["code"],shell=True)
time.sleep(2)
ps.call("taskkill /IM Code.exe",shell=True)