import requests as rs
def suuu(latitude,longitude):
    res=rs.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,wind_speed_10m")
    return res.json()


sujit=suuu(20.5937,78.9629)
print(sujit["current"]["temperature_2m"])
print(sujit["current"]["wind_speed_10m"])