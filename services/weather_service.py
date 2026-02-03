import requests
from config import config

def get_weather(city_name):
    params = {
        "q": city_name,
        "appid": config.API_KEY,
        "units": "metric"
    }
    
    try:
        response = requests.get(config.BASE_URL, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as http_err:
        if response.status_code == 404:
            return {"error": "City not found."}
        elif response.status_code == 401:
            return {"error": "Invalid API Key."}
        else:
            return {"error": f"HTTP error occurred: {http_err}"}
    except Exception as err:
        return {"error": f"An error occurred: {err}"}
