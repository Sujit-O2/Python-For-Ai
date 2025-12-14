import os

apps = {
    "chrome": "start chrome",
    "edge": "start msedge",
    "notepad": "notepad",
    "calculator": "calc",
    "paint": "mspaint",
    "cmd": "start cmd",
    "explorer": "explorer",
    "taskmanager": "taskmgr",
    "vscode": "code",
    "recyclebin": "start shell:RecycleBinFolder"
    
}

def open_app(app_name):
    app_name = app_name.lower()
    if app_name in apps:
        os.system(apps[app_name])
    else:
        print("Application not recognized")

open_app("chrome")
open_app("edge")
open_app("notepad")
open_app("calculator")
open_app("paint")
open_app("recyclebin")

