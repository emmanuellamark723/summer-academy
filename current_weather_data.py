import requests

weather_url = "https://api.open-meteo.com/v1/forecast"
# weather_params = {
#     "latitude": lat,
#     "longitude": lon,
#     "current_weather": True
# }
weather_res = requests.get(weather_url, params=weather_params).json()

# Printing the fetched weather info, we can remove this step later
print(weather_res)