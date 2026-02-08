"""
Weather App - A beautiful PyQt5 weather application
Fetches real-time weather data from OpenWeatherMap API
"""

import sys
import requests
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QLineEdit, 
                             QPushButton, QVBoxLayout, QHBoxLayout, QFrame)
from PyQt5.QtCore import Qt, QTimer, QPropertyAnimation, QEasingCurve
from PyQt5.QtGui import QFont, QPalette, QColor, QLinearGradient, QBrush

class WeatherApp(QWidget):
    """
    Main Weather Application Window
    Displays current weather information with a modern, gradient-based UI
    """
    
    def __init__(self):
        """Initialize the Weather App with all UI components"""
        super().__init__()
        self.api_key = "0df7904d6b1090719eeef54cf330c703"
        self.is_celsius = True  # Temperature unit toggle
        self.current_temp_k = 0  # Store temperature in Kelvin for conversion
        
        # Window configuration
        self.setGeometry(600, 200, 550, 750)
        self.setWindowTitle("Weather App")
        
        # Initialize UI components
        self.create_widgets()
        self.setup_layout()
        self.apply_styles()
        self.setup_connections()
        
    def create_widgets(self):
        """Create all UI widgets"""
        # Header
        self.title_label = QLabel("Weather Dashboard")
        self.title_label.setObjectName("title_label")
        
        # Search section
        self.city_label = QLabel("🔍 Enter City Name")
        self.city_label.setObjectName("city_label")
        
        self.city_input = QLineEdit()
        self.city_input.setPlaceholderText("e.g., London, New York, Tokyo...")
        self.city_input.setObjectName("city_input")
        
        self.search_button = QPushButton("Get Weather")
        self.search_button.setObjectName("search_button")
        
        # Main weather display
        self.temp_label = QLabel("")
        self.temp_label.setObjectName("temp_label")
        
        self.emoji_label = QLabel("")
        self.emoji_label.setObjectName("emoji_label")
        
        self.description_label = QLabel("")
        self.description_label.setObjectName("description_label")
        
        # Temperature unit toggle button
        self.unit_toggle_button = QPushButton("°F")
        self.unit_toggle_button.setObjectName("unit_toggle")
        self.unit_toggle_button.setFixedSize(70, 35)
        self.unit_toggle_button.setToolTip("Switch to Fahrenheit")
        
        # Additional weather info cards
        self.info_frame = QFrame()
        self.info_frame.setObjectName("info_frame")
        
        self.feels_like_label = QLabel("--")
        self.feels_like_label.setObjectName("info_label")
        self.feels_like_title = QLabel("Feels Like")
        self.feels_like_title.setObjectName("info_title")
        
        self.humidity_label = QLabel("--")
        self.humidity_label.setObjectName("info_label")
        self.humidity_title = QLabel("💧 Humidity")
        self.humidity_title.setObjectName("info_title")
        
        self.wind_label = QLabel("--")
        self.wind_label.setObjectName("info_label")
        self.wind_title = QLabel("💨 Wind")
        self.wind_title.setObjectName("info_title")
        
        # Set alignment for all labels
        for label in [self.title_label, self.city_label, self.temp_label, 
                     self.emoji_label, self.description_label]:
            label.setAlignment(Qt.AlignCenter)
            
    def setup_layout(self):
        """Arrange widgets in the layout"""
        main_layout = QVBoxLayout()
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(30, 30, 30, 30)
        
        # Header
        main_layout.addWidget(self.title_label)
        main_layout.addSpacing(10)
        
        # Search section
        main_layout.addWidget(self.city_label)
        
        search_layout = QHBoxLayout()
        search_layout.addWidget(self.city_input)
        search_layout.addWidget(self.search_button)
        main_layout.addLayout(search_layout)
        
        main_layout.addSpacing(20)
        
        # Weather display with unit toggle
        temp_layout = QHBoxLayout()
        temp_layout.addStretch()
        temp_layout.addWidget(self.temp_label)
        temp_layout.addWidget(self.unit_toggle_button, alignment=Qt.AlignTop)
        temp_layout.addStretch()
        main_layout.addLayout(temp_layout)
        
        main_layout.addWidget(self.emoji_label)
        main_layout.addWidget(self.description_label)
        
        main_layout.addSpacing(20)
        
        # Info cards layout
        info_layout = QHBoxLayout()
        info_layout.setSpacing(15)
        
        # Feels like card
        feels_card = QVBoxLayout()
        feels_card.addWidget(self.feels_like_title, alignment=Qt.AlignCenter)
        feels_card.addWidget(self.feels_like_label, alignment=Qt.AlignCenter)
        feels_frame = QFrame()
        feels_frame.setObjectName("info_card")
        feels_frame.setLayout(feels_card)
        
        # Humidity card
        humidity_card = QVBoxLayout()
        humidity_card.addWidget(self.humidity_title, alignment=Qt.AlignCenter)
        humidity_card.addWidget(self.humidity_label, alignment=Qt.AlignCenter)
        humidity_frame = QFrame()
        humidity_frame.setObjectName("info_card")
        humidity_frame.setLayout(humidity_card)
        
        # Wind card
        wind_card = QVBoxLayout()
        wind_card.addWidget(self.wind_title, alignment=Qt.AlignCenter)
        wind_card.addWidget(self.wind_label, alignment=Qt.AlignCenter)
        wind_frame = QFrame()
        wind_frame.setObjectName("info_card")
        wind_frame.setLayout(wind_card)
        
        info_layout.addWidget(feels_frame)
        info_layout.addWidget(humidity_frame)
        info_layout.addWidget(wind_frame)
        
        main_layout.addLayout(info_layout)
        main_layout.addStretch()
        
        self.setLayout(main_layout)
        
    def apply_styles(self):
        """Apply modern stylesheet with monochrome dark theme"""
        self.setStyleSheet("""
            QWidget {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #1a1a1a, stop:0.5 #2d2d2d, stop:1 #1a1a1a);
                color: #e0e0e0;
                font-family: 'Segoe UI', 'San Francisco', 'Helvetica Neue', Arial, sans-serif;
            }
            
            QLabel#title_label {
                font-size: 36px;
                font-weight: bold;
                color: #ffffff;
                text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.5);
                padding: 10px;
            }
            
            QLabel#city_label {
                font-size: 18px;
                font-weight: 600;
                color: #b0b0b0;
                padding: 5px;
            }
            
            QLineEdit#city_input {
                font-size: 20px;
                padding: 15px 20px;
                border: 2px solid #404040;
                border-radius: 25px;
                background: #2a2a2a;
                color: #e0e0e0;
            }
            
            QLineEdit#city_input:focus {
                border: 2px solid #606060;
                background: #333333;
            }
            
            QLineEdit#city_input::placeholder {
                color: #606060;
            }
            
            QPushButton#search_button {
                font-size: 18px;
                font-weight: bold;
                padding: 15px 30px;
                border: none;
                border-radius: 25px;
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #3a3a3a, stop:1 #4a4a4a);
                color: #ffffff;
            }
            
            QPushButton#search_button:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #4a4a4a, stop:1 #5a5a5a);
            }
            
            QPushButton#search_button:pressed {
                background: #2a2a2a;
            }
            
            QPushButton#unit_toggle {
                font-size: 16px;
                font-weight: bold;
                border: 2px solid #505050;
                border-radius: 17px;
                background: #2a2a2a;
                color: #e0e0e0;
                margin-left: 10px;
            }
            
            QPushButton#unit_toggle:hover {
                background: #353535;
                border: 2px solid #606060;
            }
            
            QLabel#temp_label {
                font-size: 80px;
                font-weight: bold;
                color: #ffffff;
                text-shadow: 3px 3px 6px rgba(0, 0, 0, 0.5);
                padding: 10px;
            }
            
            QLabel#emoji_label {
                font-size: 120px;
                padding: 20px;
            }
            
            QLabel#description_label {
                font-size: 32px;
                font-weight: 500;
                color: #d0d0d0;
                text-transform: capitalize;
                text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
            }
            
            QFrame#info_card {
                background: #252525;
                border-radius: 20px;
                padding: 20px;
                border: 1px solid #3a3a3a;
                min-width: 140px;
            }
            
            QLabel#info_title {
                font-size: 16px;
                font-weight: 600;
                color: #b0b0b0;
                padding-bottom: 8px;
            }
            
            QLabel#info_label {
                font-size: 24px;
                font-weight: bold;
                color: #ffffff;
                text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.3);
            }
        """)
        
    def setup_connections(self):
        """Connect signals to slots"""
        self.search_button.clicked.connect(self.get_weather)
        self.city_input.returnPressed.connect(self.get_weather)
        self.unit_toggle_button.clicked.connect(self.toggle_temperature_unit)
        
    def get_weather(self):
        """
        Fetch weather data from OpenWeatherMap API for the entered city.
        Handles API errors and displays weather information or error messages.
        """
        city = self.city_input.text().strip()
        
        if not city:
            self.display_error("⚠️ Please enter a city name")
            return
            
        # Show loading state
        self.temp_label.setText("Loading...")
        self.emoji_label.clear()
        self.description_label.clear()
        
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={self.api_key}"
        
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            if data["cod"] == 200:
                self.display_weather(data)
                
        except requests.exceptions.HTTPError as http_error:
            match response.status_code:
                case 400:
                    self.display_error("❌ Bad Request\nPlease check your input")
                case 401:
                    self.display_error("🔒 Unauthorized\nInvalid API Key")
                case 403:
                    self.display_error("🚫 Forbidden\nAccess Denied")
                case 404:
                    self.display_error("🌍 City Not Found\nPlease try another city")
                case 500:
                    self.display_error("⚙️ Server Error\nPlease try again later")
                case 502:
                    self.display_error("🔌 Bad Gateway\nInvalid server response")
                case 503:
                    self.display_error("🔧 Service Unavailable\nServer is down")
                case 504:
                    self.display_error("⏱️ Gateway Timeout\nNo response from server")
                case _:
                    self.display_error(f"❌ HTTP Error\n{http_error}")
        
        except requests.exceptions.ConnectionError:
            self.display_error("📡 Connection Error\nCheck your internet connection")
        
        except requests.exceptions.Timeout:
            self.display_error("⏰ Timeout Error\nThe request timed out")
        
        except requests.exceptions.TooManyRedirects:
            self.display_error("🔄 Too Many Redirects\nCheck the URL")
        
        except requests.exceptions.RequestException as req_error:
            self.display_error(f"❌ Request Error\n{req_error}")
    
    def display_error(self, message):
        """
        Display error message in the UI
        
        Args:
            message (str): Error message to display
        """
        self.temp_label.setStyleSheet("font-size: 28px; color: #ffcccb;")
        self.temp_label.setText(message)
        self.emoji_label.clear()
        self.description_label.clear()
        self.feels_like_label.setText("--")
        self.humidity_label.setText("--")
        self.wind_label.setText("--")
    
    def display_weather(self, data):
        """
        Display weather information from API response
        
        Args:
            data (dict): Weather data from OpenWeatherMap API
        """
        # Reset temperature label style
        self.temp_label.setStyleSheet("")
        
        # Store temperature in Kelvin for unit conversion
        self.current_temp_k = data['main']['temp']
        feels_like_k = data['main']['feels_like']
        
        # Get weather details
        weather_id = data['weather'][0]['id']
        weather_desc = data['weather'][0]["description"]
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']
        
        # Display temperature (based on current unit)
        self.update_temperature_display()
        
        # Update feels like temperature
        if self.is_celsius:
            feels_like = feels_like_k - 273.15
            self.feels_like_label.setText(f"{feels_like:.0f}°C")
        else:
            feels_like = (feels_like_k - 273.15) * 9/5 + 32
            self.feels_like_label.setText(f"{feels_like:.0f}°F")
        
        # Update other info
        self.emoji_label.setText(self.get_weather_emoji(weather_id))
        self.description_label.setText(weather_desc)
        self.humidity_label.setText(f"{humidity}%")
        self.wind_label.setText(f"{wind_speed:.1f} m/s")
    
    def toggle_temperature_unit(self):
        """
        Toggle between Celsius and Fahrenheit
        """
        self.is_celsius = not self.is_celsius
        
        if self.is_celsius:
            self.unit_toggle_button.setText("°F")
            self.unit_toggle_button.setToolTip("Switch to Fahrenheit")
        else:
            self.unit_toggle_button.setText("°C")
            self.unit_toggle_button.setToolTip("Switch to Celsius")
        
        # Update display if weather data exists
        if self.current_temp_k > 0:
            self.update_temperature_display()
    
    def update_temperature_display(self):
        """
        Update temperature display based on current unit setting
        """
        if self.is_celsius:
            temp = self.current_temp_k - 273.15
            self.temp_label.setText(f"{temp:.0f}°C")
        else:
            temp = (self.current_temp_k - 273.15) * 9/5 + 32
            self.temp_label.setText(f"{temp:.0f}°F")
    
    @staticmethod
    def get_weather_emoji(weather_id):
        """
        Get appropriate weather emoji based on OpenWeatherMap condition ID
        
        Args:
            weather_id (int): OpenWeatherMap weather condition ID
            
        Returns:
            str: Unicode emoji representing the weather condition
        """
        # Thunderstorm
        if 200 <= weather_id <= 232:
            return "⛈️"
        # Drizzle
        elif 300 <= weather_id <= 321:
            return "🌦️"
        # Rain
        elif 500 <= weather_id <= 531:
            return "🌧️"
        # Snow
        elif 600 <= weather_id <= 622:
            return "❄️"
        # Atmosphere (fog, mist, haze, etc.)
        elif 701 <= weather_id <= 781:
            return "🌫️"
        # Clear sky
        elif weather_id == 800:
            return "☀️"
        # Few clouds
        elif weather_id == 801:
            return "🌤️"
        # Scattered/broken clouds
        elif weather_id == 802 or weather_id == 803:
            return "⛅"
        # Overcast clouds
        elif weather_id == 804:
            return "☁️"
        # Default
        else:
            return "🌡️"


def main():
    """
    Application entry point
    Creates and displays the Weather App window
    """
    app = QApplication(sys.argv)
    app.setStyle('Fusion')  # Modern look across platforms
    
    weather_app = WeatherApp()
    weather_app.show()
    
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()