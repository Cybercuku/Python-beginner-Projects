import requests
city = input("ENTER YOUR CITY: ")
response = requests.get(f"https://wttr.in/{city}?format=j1")
if response.status_code == 200:
    data = response.json()
    
    condition = data["current_condition"][0]
    print(condition)
    value = condition["weatherDesc"][0]
    print("WEATHER_DESC:",value["value"])
    print("TEMPERATURE:",condition["temp_C"])
    print("HUMIDITY:",condition["humidity"])
    print("WIND SPEED:",condition["windspeedKmph"])
    print("WEATHER CODE:",condition["weatherCode"])
elif response.status_code == 404:
    print("NOT FOUND")
else:
    print("ERROR",response.status_code)