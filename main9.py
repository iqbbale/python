# Part 9
# Python PyQt5 Digital Clock
# import sys
# from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
# from PyQt5.QtCore import QTimer, QTime, Qt
# from PyQt5.QtGui import QFont, QFontDatabase

# class DigitalClock(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.time_label = QLabel(self)
#         self.timer = QTimer(self)
#         self.initUI()

#     def initUI(self):
#         self.setWindowTitle("Digital Clock")
#         self.setGeometry(600,400,300,100)

#         vbox = QVBoxLayout()
#         vbox.addWidget(self.time_label)
#         self.setLayout(vbox)

#         self.time_label.setAlignment(Qt.AlignCenter)
        
#         self.time_label.setStyleSheet("font-size : 150px;"
#                                       "color : hsl(111, 100%,50%);")

#         self.setStyleSheet("background-color : black;")

#         font_id = QFontDatabase.addApplicationFont("DS-DIGIT.TTF")
#         font_family = QFontDatabase.applicationFontFamilies(font_id)[0]
#         my_font = QFont(font_family, 150)
#         self.time_label.setFont(my_font)

#         self.timer.timeout.connect(self.update_time)
#         self.timer.start(1000)

#         self.update_time()
    
#     def update_time(self):
#         current_time =  QTime.currentTime().toString("hh:mm:ss AP")
#         self.time_label.setText(current_time)

# if __name__ == "__main__":
#     app = QApplication(sys.argv)
#     clock = DigitalClock()
#     clock.show()
#     sys.exit(app.exec_())

# part10
# python PyQt5 StopWatch

# import sys
# from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout)
# from PyQt5.QtCore import QTimer, QTime, Qt

# class StopWatch(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.time = QTime(0,0,0,0)
#         self.time_label = QLabel("00:00:00.00", self)
#         self.start_button = QPushButton("Start", self)
#         self.stop_button = QPushButton("Stop", self)
#         self.reset_button = QPushButton("reset", self)
#         self.timer = QTimer(self)
#         self.initUI()

#     def initUI(self):
#         self.setWindowTitle("StopWatch")

#         vbox = QVBoxLayout()
#         vbox.addWidget(self.time_label)

#         self.setLayout(vbox)

#         self.time_label.setAlignment(Qt.AlignCenter )

#         hbox = QHBoxLayout()

#         hbox.addWidget(self.start_button)
#         hbox.addWidget(self.stop_button)
#         hbox.addWidget(self.reset_button)

#         vbox.addLayout(hbox)

#         self.setStyleSheet(""" 
#                 QPushButton, QLabel{
#                     padding: 20px;
#                     font-weight : bold;
#                     font-family: calibri;
#                 }
#                 QPushButton{
#                     font-size : 50px;
#                 }
#                 QLabel{
#                 font-size :120px;
#                 background-color : hsl(200,100%,85%);
#                 border-radius : 20px;
#                 }
#         """)

#         self.start_button.clicked.connect(self.start)
#         self.stop_button.clicked.connect(self.stop)
#         self.reset_button.clicked.connect(self.reset)
#         self.timer.timeout.connect(self.update_display)

#     def start(self):
#         self.timer.start(10)
    
#     def stop(self):
#         self.timer.stop()

#     def reset(self):
#         self.timer.stop()
#         self.time = QTime(0,0,0,0)
#         self.time_label.setText(self.format_time(self.time))

#     def format_time(self, time):
#         hours = time.hour()
#         minutes = time.minute()
#         second = time.second()
#         milisecond = time.msec() // 10
#         return f"{hours:02}:{minutes:02}:{second:02}.{milisecond:02}"

#     def update_display(self):
#         self.time = self.time.addMSecs(10)
#         self.time_label.setText(self.format_time(self.time))

# if __name__ == "__main__":
#     app = QApplication(sys.argv)
#     stopwatch = StopWatch()
#     stopwatch.show()
#     sys.exit(app.exec_())

# APIII BROO WE LEARN ABOUT API NOW 
import sys
import requests
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout
from PyQt5.QtCore import Qt

class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.city_label = QLabel("Enter City Name: ", self)
        self.city_input = QLineEdit(self)
        self.get_weather_button = QPushButton("Get Weather", self)
        self.temperature_label = QLabel( self)
        self.emoji_label = QLabel( self)
        self.description_label = QLabel( self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Weather App")

        vbox = QVBoxLayout()

        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.temperature_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)

        self.setLayout(vbox)

        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)

        self.city_label.setObjectName("city_label")
        self.city_input.setObjectName("city_input")
        self.get_weather_button.setObjectName("get_weather_button")
        self.temperature_label.setObjectName("temperature_label")
        self.emoji_label.setObjectName("emoji_label")
        self.description_label.setObjectName("description_label")

        self.setStyleSheet(""" 
            QLabel, QPushButton{
                font-family :  calibri;
            }
            QLabel#city_label{
                font-size : 40px;
                font-style: italic;
            }
            QLineEdit#city_input{
                font-size : 40px;
            }
            QPushButton#get_weather_button{
                font-size : 30px;
                font-weight : bold;
            }
            QLabel#temperature_label{
                font-size: 75px;
            }
            QLabel#emoji_label{
                font-size: 100px;
                font-family : Segoe UI emoji
            }
            QLabel#description_label{
                font-size : 50px;
            }
        """)

        self.get_weather_button.clicked.connect(self.get_weather)

    def get_weather(self):
        
        api_key = "7d6ff1a1bdb477a5d06cc35bbcd223fc"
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
                    self.display_error("Bad Request:\nPlease check your input")
                case 401:
                    self.display_error("Unautorized:\nInvalid API key")
                case 403:
                    self.display_error("Forbidden:\nAccess is denied")
                case 404:
                    self.display_error("Not Found:\nCity not found")
                case 500:
                    self.display_error("Internal Server Error:\nPleass try again later")
                case 502:
                    self.display_error("Bad Gateway:\nInvalid response from the server")
                case 503:
                    self.display_error("Server Unvaliable:\nServer is down")
                case 504:
                    self.display_error("Gateway Timeout:\nNo response from ther server")
                case _:
                    self.display_error(f"HTTP error occured:\n{http_error}")

        except requests.exceptions.ConnectionError:
            print("Connection Error:\nCheck your internet connection")
        except requests.exceptions.Timeout:
            print("Timeout Error:\nThe request timeout")
        except requests.exceptions.TooManyRedirect:
            print("Too many Redirects:\nCheck the URL")
        except requests.exceptions.RequestException as req_error:
            print(f" request error:\n{req_error}")

    def display_error(self,message):
        self.temperature_label.setStyleSheet("font-size : 30px")
        self.temperature_label.setText(message)
        self.emoji_label.clear()
        self.description_label.clear()

    def display_weather(self,data):
        self.temperature_label.setStyleSheet("font-size : 75px")
        temperature_k = data["main"]["temp"]
        temperature_c = temperature_k - 273.15
        temperature_f = (temperature_k * 9/5) - 459.67
        weather_id = data["weather"][0]["id"]
        weather_description = data["weather"][0]["description"]
        
        self.temperature_label.setText(f"{temperature_f:.0f}°F")
        self.emoji_label.setText(self.get_weather_emoji(weather_id))
        self.description_label.setText(weather_description)

    @staticmethod
    def get_weather_emoji(weather_id):
        
        if 200 <= weather_id <= 232:
            return "⛈️"
        elif 300 <= weather_id <= 321:
            return "🌦️"
        elif 500 <= weather_id <= 531:
            return "🌧️"
        elif 600 <= weather_id <= 622:
            return "❄️"
        elif 700 <= weather_id <= 741:
            return "🍃"
        elif weather_id ==  762:
            return "🌋"
        elif weather_id == 771:
            return "🍃"
        elif weather_id == 781:
            return "🌪️"
        elif weather_id == 800:
            return "☀️"
        elif 801 <= weather_id <= 804:
            return "☁️"
        else:
            return ""

if __name__ == "__main__":
    app = QApplication(sys.argv)
    whether_app = WeatherApp()
    whether_app.show()
    sys.exit(app.exec_())