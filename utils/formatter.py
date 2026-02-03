def format_weather_output(data):
    city = data["name"]
    temp = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    condition = data["weather"][0]["description"].title()
    
    output = f"\n{'-'*40}\n"
    output += f"Weather in {city}\n"
    output += f"{'-'*40}\n"
    output += f"Temperature: {temp}°C\n"
    output += f"Humidity: {humidity}%\n"
    output += f"Condition: {condition}\n"
    output += f"{'-'*40}\n"
    
    return output
