import requests
def get_weather(city):
    apikey = "537529e0e0ecf5feafdb53f4d1d90b60"
    baseurl = "http://api.openweathermap.org/data/2.5/weather"
    params = {
        'q': city,
        'appid': apikey,
        'units': 'metric'
    }
    response=requests.get(baseurl, params=params)
    data=response.json()
    print(f"Current weather in {city}:")
    print(f"Temp: {data['main']['temp']}°C")
a=input("Enter city name:\n")
get_weather(a)    
