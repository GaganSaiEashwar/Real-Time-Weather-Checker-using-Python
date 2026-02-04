import sys
import requests
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel,
                             QLineEdit, QPushButton, QVBoxLayout)
from PyQt5.QtCore import Qt


class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.city_label = QLabel("Enter city name", self)
        self.city_input = QLineEdit(self)
        self.get_weather_button = QPushButton("Get Weather", self)
        self.temperature_label = QLabel("70°F", self)
        self.emoji_label = QLabel("☀️", self)
        self.description_label = QLabel("Sunny", self)

        self.initUI()

    def initUI(self):
        self.setWindowTitle("Real-Time Weather Checker")
        self.setFixedSize(420, 550)

        vbox = QVBoxLayout()
        vbox.setSpacing(15)
        vbox.setContentsMargins(20, 20, 20, 20)

        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        vbox.addSpacing(15)
        vbox.addWidget(self.temperature_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)

        self.setLayout(vbox)

        for widget in [self.city_label, self.city_input,
                       self.temperature_label, self.emoji_label,
                       self.description_label]:
            widget.setAlignment(Qt.AlignCenter)

        self.city_label.setObjectName("city_label")
        self.city_input.setObjectName("city_input")
        self.get_weather_button.setObjectName("get_weather_button")
        self.temperature_label.setObjectName("temperature_label")
        self.emoji_label.setObjectName("emoji_label")
        self.description_label.setObjectName("description_label")

        self.setStyleSheet("""
            QWidget {
                background-color: #0f172a;
                color: white;
                font-family: Calibri;
            }

            QLabel#city_label {
                font-size: 36px;
                font-style: italic;
            }

            QLineEdit#city_input {
                font-size: 32px;
                padding: 10px;
                border-radius: 12px;
                background: #1e293b;
                border: 2px solid #38bdf8;
                color: white;
            }

            QPushButton#get_weather_button {
                font-size: 28px;
                padding: 12px;
                border-radius: 14px;
                background: #38bdf8;
                color: black;
                font-weight: bold;
            }

            QPushButton#get_weather_button:hover {
                background: #0ea5e9;
            }

            QLabel#temperature_label {
                font-size: 72px;
                font-weight: bold;
            }

            QLabel#emoji_label {
                font-size: 95px;
                font-family: Segoe UI Emoji;
            }

            QLabel#description_label {
                font-size: 42px;
                text-transform: capitalize;
            }
        """)

        self.get_weather_button.clicked.connect(self.get_weather)

    def get_weather(self):
        api_key = "f980a8526a2151a122c1d81cb99aba90"
        city = self.city_input.text()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"

        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            if data["cod"] == 200:
                self.display_weather(data)

        except requests.exceptions.HTTPError as http_error:
            match response.status_code:
                case 400:
                    self.display_error("Bad request\nCheck input")
                case 401:
                    self.display_error("Invalid API key")
                case 404:
                    self.display_error("City not found")
                case _:
                    self.display_error(str(http_error))

        except requests.exceptions.RequestException:
            self.display_error("Network error")

    def display_error(self, message):
        self.temperature_label.setStyleSheet("font-size: 32px;")
        self.temperature_label.setText(message)
        self.emoji_label.clear()
        self.description_label.clear()

    def display_weather(self, data):
        self.temperature_label.setStyleSheet("font-size: 72px;")
        temperature_k = data["main"]["temp"]
        temperature_f = (temperature_k * 9/5) - 459.67
        weather_id = data["weather"][0]["id"]
        description = data["weather"][0]["description"]

        self.temperature_label.setText(f"{temperature_f:.0f}°F")
        self.emoji_label.setText(self.get_weather_emoji(weather_id))
        self.description_label.setText(description)

    @staticmethod
    def get_weather_emoji(weather_id):
        if 200 <= weather_id <= 232:
            return "⛈️"
        elif 300 <= weather_id <= 321:
            return "🌦️"
        elif 500 <= weather_id <= 531:
            return "🌧️"
        elif 600 <= weather_id <= 622:
            return "🌨️"
        elif 701 <= weather_id <= 741:
            return "🌫️"
        elif weather_id == 800:
            return "☀️"
        elif 801 <= weather_id <= 804:
            return "☁️"
        else:
            return ""


if __name__ == "__main__":
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())
