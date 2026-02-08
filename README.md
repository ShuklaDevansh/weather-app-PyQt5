# ⛅ Weather App

A beautiful, modern weather application built with PyQt5 that provides real-time weather information for any city worldwide.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![PyQt5](https://img.shields.io/badge/PyQt5-5.15+-green.svg)

## ✨ Features

- 🌍 **Real-time Weather Data** - Get current weather for any city worldwide
- 🌙 **Monochrome Dark Theme** - Sleek, minimal design that's easy on the eyes
- 🌡️ **Temperature Toggle** - Switch between Celsius and Fahrenheit
- 💨 **Detailed Information** - View temperature, feels-like, humidity, and wind speed
- 🎯 **Smart Weather Icons** - Context-aware emoji based on weather conditions
- ⌨️ **Keyboard Support** - Press Enter to search
- 🔍 **Error Handling** - Clear, user-friendly error messages

## 📸 Screenshots

### Main Interface
![Weather App Main View](screenshots/screenshot-main.png)

### Dark Theme
![Monochrome Dark Theme](screenshots/screenshot-dark-theme.png)

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/weather-app.git
cd weather-app
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install PyQt5 requests
```

### Step 3: Get Your API Key

1. Visit [OpenWeatherMap](https://openweathermap.org/api)
2. Sign up for a free account
3. Generate your API key
4. Open `config.py` and replace the API_KEY value:

```python
API_KEY = "your_api_key_here"
```

### Step 4: Run the Application

```bash
python main.py
```

## 🎯 Usage

1. **Enter a city name** in the search box (e.g., "London", "New York", "Tokyo")
2. **Click "Get Weather"** or press **Enter**
3. **View the weather information** including:
   - Current temperature
   - Weather condition with emoji
   - Feels-like temperature
   - Humidity percentage
   - Wind speed
4. **Toggle temperature units** by clicking the °F/°C button

## 📁 Project Structure

```
weather-app/
│
├── main.py              # Main application file
├── config.py            # Configuration and API settings
├── requirements.txt     # Python dependencies
├── README.md           # Project documentation
└── .gitignore          # Git ignore rules
```

## 🛠️ Technologies Used

- **Python 3.8+** - Programming language
- **PyQt5** - GUI framework for desktop applications
- **Requests** - HTTP library for API calls
- **OpenWeatherMap API** - Weather data provider

## 🎨 Features Breakdown

### Temperature Conversion
- Seamless switching between Celsius and Fahrenheit
- Automatic conversion for all temperature values

### Weather Icons
The app uses context-aware emojis based on OpenWeatherMap condition codes:
- ⛈️ Thunderstorm (200-232)
- 🌦️ Drizzle (300-321)
- 🌧️ Rain (500-531)
- ❄️ Snow (600-622)
- 🌫️ Fog/Mist (701-781)
- ☀️ Clear Sky (800)
- 🌤️ Few Clouds (801)
- ⛅ Scattered Clouds (802-803)
- ☁️ Overcast (804)

### Error Handling
Comprehensive error handling for:
- Invalid city names
- Network connectivity issues
- API errors
- Timeout issues


## 🙏 Acknowledgments

- Weather data provided by [OpenWeatherMap](https://openweathermap.org/)
- Built with [PyQt5](https://www.riverbankcomputing.com/software/pyqt/)
- Icons: Unicode Emoji


---

Made by Devansh Shukla