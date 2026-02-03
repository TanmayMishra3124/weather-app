import sys
from services.weather_service import get_weather
from utils.validators import validate_city
from utils.formatter import format_weather_output

def main():
    while True:
        try:
            city = input("Enter city name (or 'quit' to exit): ")
            
            if city.lower() == 'quit':
                print("Goodbye!")
                break
                
            if not validate_city(city):
                print("Invalid city name. Please try again.")
                continue
                
            weather_data = get_weather(city)
            
            if "error" in weather_data:
                print(f"Error: {weather_data['error']}")
            else:
                print(format_weather_output(weather_data))
                
        except KeyboardInterrupt:
            print("\nGoodbye!")
            sys.exit(0)

if __name__ == "__main__":
    main()
