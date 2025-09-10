if "current_weather" in weather_res:
        temp = weather_res["current_weather"]["temperature"]
        wind = weather_res["current_weather"]["windspeed"]
        weather_info = f"{city}: {temp}°C, Wind {wind} km/h"

        print("Weather:", weather_info)

        notification.notify(
            title="Weather Update",
            message=weather_info,
            timeout=5
        )
    else:
        print("Weather data not found")
else:
    print("City not found")