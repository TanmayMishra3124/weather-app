# 🌦️ Weather App (Python)

A **clean, real-world Python project** that demonstrates API usage, error handling, and modular design. This application features both a **CLI** and a **REST API** to fetch real-time weather data using the OpenWeatherMap API.

## 📌 Features

*   **Real-time Weather**: Fetches current temperature, humidity, and weather conditions.
*   **Robust Error Handling**: Gracefully handles invalid city names, network issues, and API limit errors.
*   **Clean Architecture**: Modular code structure separating concerns (Config, Services, Utils).
*   **Dual Interface**: Supports both Command Line Interface (CLI) and HTTP REST API.

## 🧰 Tech Stack

*   **Language**: Python 3
*   **Framework**: Flask (for API)
*   **API**: OpenWeatherMap API
*   **Libraries**: `requests`, `flask`

## 🔗 API Used

**OpenWeatherMap Current Weather Data**
*   Endpoint: `https://api.openweathermap.org/data/2.5/weather`
*   Parameters: `q` (City), `appid` (API Key), `units` (metric)

## 📁 Folder Structure

```
.
├── main.py              # CLI Entry Point
├── app.py               # Flask API Entry Point
├── config/
│   └── config.py            # API key & base URL
├── services/
│   └── weather_service.py   # API call & response handling
├── utils/
│   ├── formatter.py         # Format output
│   └── validators.py        # Input validation
├── requirements.txt
└── README.md
```

## 🚀 How to Run

1.  **Clone the repository** (if applicable) or navigate to the project folder.

2.  **Create and Activate Virtual Environment**:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure API Key**:
    *   Open `config/config.py`.
    *   Replace `YOUR_API_KEY` with your actual OpenWeatherMap API key.

### Option 1: Run CLI
```bash
python3 main.py
```

### Option 2: Run Flask API
1.  **Start the server**:
    ```bash
    python3 app.py
    ```
2.  **Test the endpoint** (in a new terminal):
    ```bash
    curl "http://127.0.0.1:5000/api/weather?city=London"
    ```

## 🌐 API Documentation

### Get Weather
**Endpoint**: `/api/weather`
**Method**: `GET`
**Query Parameters**:
*   `city` (required): Name of the city (e.g., `London`).

**Success Response (200)**:
```json
{
  "base": "stations",
  "clouds": { "all": 75 },
  "cod": 200,
  "coord": { "lat": 51.51, "lon": -0.13 },
  "dt": 1695400000,
  "id": 2643743,
  "main": {
    "feels_like": 14.5,
    "humidity": 60,
    "pressure": 1012,
    "temp": 15.5,
    "temp_max": 16.0,
    "temp_min": 15.0
  },
  "name": "London",
  "sys": { "country": "GB", ... },
  "timezone": 3600,
  "visibility": 10000,
  "weather": [
    { "description": "broken clouds", "icon": "04d", "id": 803, "main": "Clouds" }
  ],
  "wind": { "deg": 220, "speed": 4.1 }
}
```

**Error Response (400/404)**:
```json
{
  "error": "City parameter is required"
}
```
