import pandas,requests,matplotlib,datetime
def get7days():
    atenow=datetime.datetime.today()
    before7days=atenow-datetime.timedelta(days=7)
    statrdate=before7days.strftime("%Y-%m-%d")
    nowdate=atenow.strftime("%Y-%m-%d")
    url = f"https://api.open-meteo.com/v1/forecast?latitude=48.85&longitude=2.35&start_date={statrdate}&end_date={nowdate}&daily=temperature_2m_max,temperature_2m_min"
    data=requests.get(url).json();
    return data
    
    
    
data=get7days()
for i in range(0,7):
    print("date:",data['daily']['time'][i]," max temp:",data['daily']['temperature_2m_max'][i]," min temp:",data['daily']['temperature_2m_min'][i])
    

    
    
