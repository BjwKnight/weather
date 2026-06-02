import requests

url1 = "https://api.weather.gov/points/40.1934,-85.3864"

response1 = requests.get(url1)
data = response1.json()

forecast_url = data["properties"]["forecast"]

response2 = requests.get(forecast_url)
forecast_data = response2.json()

periods = forecast_data["properties"]["periods"]

for period in periods:
    print("\nName:", period["name"])
    print("Temperature:", period["temperature"])
    print("Forecast:", period["detailedForecast"])