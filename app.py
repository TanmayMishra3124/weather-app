from flask import Flask, request, jsonify
from services.weather_service import get_weather

app = Flask(__name__)

@app.route('/api/weather', methods=['GET'])
def weather_endpoint():
    city = request.args.get('city')
    
    if not city:
        return jsonify({"error": "City parameter is required"}), 400
        
    data = get_weather(city)
    
    if "error" in data:
        status_code = 404 if data["error"] == "City not found." else 500
        return jsonify(data), status_code
        
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)
