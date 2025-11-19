import pandas as pg,requests,matplotlib.pyplot as plt,datetime,os
def get7days():
    atenow=datetime.datetime.today()
    before7days=atenow-datetime.timedelta(days=7)
    statrdate=before7days.strftime("%Y-%m-%d")
    nowdate=atenow.strftime("%Y-%m-%d")
    url = f"https://api.open-meteo.com/v1/forecast?latitude=48.85&longitude=2.35&start_date={statrdate}&end_date={nowdate}&daily=temperature_2m_max,temperature_2m_min"
    data=requests.get(url).json();
    return data
    
    
    
data=get7days()
print(data)
for i in range(0,7):
    print("date:",data['daily']['time'][i]," max temp:",data['daily']['temperature_2m_max'][i]," min temp:",data['daily']['temperature_2m_min'][i])
data=data['daily']
df=pg.DataFrame({
    'date':data['time'],
    "max temp":data["temperature_2m_max"],
    "min temp":data["temperature_2m_min"]
})
df['date']=pg.to_datetime(df["date"])
print(df)

plt.figure(figsize=(10, 6))
plt.plot(df['date'], df['max temp'], marker='o', label='Max Temp')
plt.plot(df['date'], df['min temp'], marker='o', label='Min Temp')

plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.title('india Weather - Past 7 Days')
plt.legend()

plt.xticks(rotation=0)
plt.tight_layout()

# Save the plot
plt.show()
if not os.path.exists("data"):
    os.makedirs("data")
df.to_csv("data/sujitind.csv",index=False)