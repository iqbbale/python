# pyhton writing files (.txt, .json, .csv)

# employees = ["crabs", "spombob", "patrick", "squidword"]
# file_path = "C:/Users/iqbal/Desktop/output.txt"

# employees = ["Crabs", "Spombob", "Squidword", "Patrick"]

# file_path = "C:/Users/iqbal/Desktop/output.txt"
# try:
#     with open(file_path, "w") as file:
#         for employee in employees:
#             file.write(employee + " ")
#         print(f"txt file '{file_path}' was create")
# except FileExistsError:
#     print("That file alredy exsist")


# "w" → write (tulis, akan buat file baru atau timpa file lama)

# "a" → append (tambahkan ke file yang sudah ada)

# "r" →a read (baca)
# "x" → Mencoba membuat file baru, tapi kalau file sudah ada, akan error
 
# import json

# employee = {
#     "name" : "Spombob",
#     "age" : 30,
#     "job" : "cook"
# }

# file_path = "C:/Users/iqbal/Desktop/output.json"
# try:
#     with open(file_path, "w") as file:
#         json.dump(employee, file, indent=4)
#         print(f"json file '{file_path}' was create")
# except FileExistsError:
#     print("That file alredy exsist")

# “Indentasi” = jarak atau spasi di depan baris kode yang menunjukkan blok kode di Python.
# json.dump() Jumlah spasi untuk membuat format JSON rapi (opsional). Fungsi json.dump() digunakan untuk menyimpan (menulis) data Python (seperti dictionary, list, dsb) ke dalam file JSON di komputer kamu.

# csv
# import json
# import csv

# the_bilionarie = [["name","job","age"],
#                   ["Iqbal","Trader and Dev Blockchain", 20],
#                   ["Adar","Trader and Finnacial", 22]]

# file_pat = "C:/Users/iqbal/Desktop/output.csv"

# try:
#     with open(file_pat,"w",newline="") as bilionarie:
#         write = csv.writer(bilionarie)
#         for i in the_bilionarie:
#             write.writerow(i)
#         print(f"csv file {file_pat} was created")
# except FileExistsError:
#     print("File Havee Been Exist")

# python reading files (.txt, .json, .csv)

# file_path = "C:/Users/iqbal/Desktop/output.txt"

# try:
#     with open(file_path, "r") as file:
#         content = file.read()
#         print(content)
# except FileNotFoundError:
#     print("File not found there")
# except PermissionError:
#     print("File Denied To Continue")

# .json
# import json
# file_path = "C:/Users/iqbal/Desktop/output.json"

# try:
#     with open(file_path, "r") as file:
#         content = json.load(file)
#         print(content["name"])
# except FileNotFoundError:
#     print("That file was not found")
# except PermissionError:
#     print("You dont have permission to read that file")

# csv
# import csv
# file_path = "C:/Users/iqbal/Desktop/output.csv"

# try:
#     with open(file_path, "r") as file:
#         content = csv.reader(file)
#         for line in content:
#             print(line[0])
# except FileNotFoundError:
#     print("That file was not found")
# except PermissionError:
#     print("You dont have permission to read that file")

# to see time now 
# import datetime

# date = datetime.date(2025, 10, 31)
# today = datetime.date.today()
# time = datetime.time(12,10,10)
# now = datetime.datetime.now()

# now = now.strftime("%H:%M:%S %d-%m-%Y")

# target_datetime = datetime.datetime(2030, 1, 2, 12, 30, 1)
# current_datetime = datetime.datetime.now()

# if target_datetime < current_datetime:
#     print("Targert date has passed")
# else:
#     print("Target date has not passed")

# print(date)
# print(today)
# print(time)
# print(now)

# H = HOURS, M = MINUTES, S = SECOND
# | Kode | Arti                                 | Contoh hasil |
# | ---- | ------------------------------------ | ------------ |
# | `%H` | Jam (24 jam, 00–23)                  | `14`         |
# | `%I` | Jam (12 jam, 01–12)                  | `02`         |
# | `%p` | AM / PM                              | `AM`         |
# | `%M` | Menit (00–59)                        | `09`         |
# | `%S` | Detik (00–59)                        | `45`         |
# | `%f` | Mikrodetik (000000–999999)           | `123456`     |
# | `%z` | Offset zona waktu (misal `+0700`)    | `+0700`      |
# | `%Z` | Nama zona waktu (misal `WIB`, `UTC`) | `UTC`        |
# 📅 Kode Format Tanggal
# | Kode | Arti                                                    | Contoh hasil |
# | ---- | ------------------------------------------------------- | ------------ |
# | `%d` | Tanggal (01–31)                                         | `18`         |
# | `%m` | Bulan (01–12)                                           | `10`         |
# | `%y` | Tahun 2 digit                                           | `25`         |
# | `%Y` | Tahun 4 digit                                           | `2025`       |
# | `%b` | Nama bulan singkat (EN)                                 | `Oct`        |
# | `%B` | Nama bulan lengkap (EN)                                 | `October`    |
# | `%a` | Nama hari singkat (EN)                                  | `Sat`        |
# | `%A` | Nama hari lengkap (EN)                                  | `Saturday`   |
# | `%w` | Nomor hari dalam seminggu (0 = Minggu, 6 = Sabtu)       | `6`          |
# | `%j` | Hari keberapa dalam setahun (001–366)                   | `291`        |
# | `%U` | Minggu keberapa dalam tahun (dengan Minggu awal minggu) | `41`         |
# | `%W` | Minggu keberapa dalam tahun (dengan Senin awal minggu)  | `41`         |

# python Alaram Clock

# import time
# import datetime
# import pygame

# def set_alaram(alaram_time):
#     print(f"Alaram set for {alaram_time}")
#     sound_file = "my_music.mp3 (online-audio-converter.com).mp3"
#     is_running = True

#     while is_running:
#         current_time = datetime.datetime.now().strftime("%H:%M:%S")
#         print(current_time)

#         if current_time == alaram_time:
#             print("WAKE UP!😂")
            
#             pygame.mixer.init()
#             pygame.mixer.music.load(sound_file)
#             pygame.mixer.music.play()

#             while pygame.mixer.music.get_busy():
#                 time.sleep(1)
            
#             is_running = False

#         time.sleep(1)

# if __name__ == "__main__":
#     alaram_time = input("Enter the alaram the time (HH:MM:SS): ")
#     set_alaram(alaram_time)

# pygame.display 	Membuat dan mengatur jendela game
# pygame.event 	Menerima input dari keyboard, mouse, dll
# pygame.image 	Menampilkan dan memanipulasi gambar
# pygame.mixer 	Memutar suara dan musik
# pygame.time 	Mengatur kecepatan frame dan waktu
# pygame.draw 	Menggambar bentuk (lingkaran, persegi, garis)

# multithreading = used to perform multiple tasks conccurently (multitasking)
#                  Good for I(input)/O(output) bound tasks like reading files or fecting data from APIs
#                  threading.Thread(target = my_function)

# import threading
# import time

# def bilionarie(name,job):
#     time.sleep(2)
#     print(f"Hello the bilionarie you exacly {name} and your job is {job}")

# def partner():
#     time.sleep(4)
#     print("your partner is adar alrigh? he is the fundamental trader is't?")

# def balance(money):
#     time.sleep(6)
#     print(f"and your balance money now is? {money}")

# the_best_one = threading.Thread(target=bilionarie, args=("Iqbal","Trader and Dev Blockchain",))
# the_best_one.start()
# him_partner = threading.Thread(target=partner)
# him_partner.start()
# they_balance = threading.Thread(target=balance, args=("100 bilion dollar",))
# they_balance.start()

# the_best_one.join()
# him_partner.join()
# they_balance.join()

# print("HAVE DONE THNKS")

# How to conect to an API using python
# | Atribut                | Kegunaan                                                              |
# | ---------------------- | --------------------------------------------------------------------- |
# | `response.status_code` | Menunjukkan apakah permintaan berhasil (200), gagal (404), dll.       |
# | `response.text`        | Isinya data mentah dari server (biasanya teks JSON).                  |
# | `response.json()`      | Mengubah teks JSON jadi **dictionary Python** supaya gampang dipakai. |

# import requests

# base_url ="https://pokeapi.co/api/v2/"

# def get_pokemon_info(name):
#     url = f"{base_url}/pokemon/{name}"
#     response = requests.get(url)
#     # print(response)

#     if response.status_code == 200:
#         pokemon_data = response.json()
#         return pokemon_data
#     else:
#         print(f"Failed too retrieve data {response.status_code}")

# # pokemon_name = "pikachu"
# pokemon_name = "typhlosion"
# pokemon_info = get_pokemon_info(pokemon_name)

# if pokemon_info:
#     print(f"Name : {pokemon_info["name"].capitalize()}")
#     print(f"Id : {pokemon_info["id"]}")
#     print(f"Height : {pokemon_info["height"]}")
#     print(f"Weight : {pokemon_info["weight"]}")

# PyQt5 introduction

# Part O1

# import sys
# from PyQt5.QtWidgets import QApplication, QMainWindow
# from PyQt5.QtGui import QIcon

# class MainWindow(QMainWindow):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("My cool first GUI")
#         # self.setGeometry(x, y, width, height)
#         self.setGeometry(700, 300, 500, 500)
#         self.setWindowIcon(QIcon("fireblue.jpg"))

# def main():
#     app = QApplication(sys.argv)
#     window = MainWindow()
#     window.show()
#     sys.exit(app.exec_())

# if __name__ == "__main__":
#     main()

# Part 02
# import sys
# from PyQt5.QtWidgets import QApplication,QMainWindow ,QLabel
# from PyQt5.QtGui import QFont
# from PyQt5.QtCore import Qt

# class MainWindow(QMainWindow):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("My cool first GUI")
#         # self.setGeometry(x, y, width, height)
#         self.setGeometry(700, 300, 500, 500)
        
#         label = QLabel("Hello", self)
#         label.setFont(QFont("Arial", 30))
#         label.setGeometry(0,0,500,100)
#         label.setStyleSheet("color: #1fff5a;"
#                             "background-color :light-blue;"
#                             "font-weight : bold;"
#                             "font-style : italic;"
#                             "text-decoration : underline")
        
        # label.setAlignment(Qt.AlignTop) # Vertically top
        # label.setAlignment(Qt.AlignBottom) # Vertically bottom
        # label.setAlignment(Qt.AlignVCenter) # Vertically Center
        # label.setAlignment(Qt.AlignRight) # Vertically Horizontally Right
        # label.setAlignment(Qt.AlignHCenter) # Vertically Horizontally Center
        # label.setAlignment(Qt.AlignLeft) # Vertically Horizontally Left
        
        # label.setAlignment(Qt.AlignHCenter | Qt.AlignTop) # Center & Top
        # label.setAlignment(Qt.AlignHCenter | Qt.AlignBottom) # Center & Bottom
        # label.setAlignment(Qt.AlignHCenter | Qt.AlignVCenter) # Center & Center
        # label.setAlignment(Qt.AlignHCenter) # Center & Center

# def main():
#     app = QApplication(sys.argv)
#     window = MainWindow()
#     window.show()
#     sys.exit(app.exec_())

# if __name__ == "__main__":
#     main()

# Part 03

# import sys
# from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
# from PyQt5.QtGui import QIcon, QPixmap

# class MainWindow(QMainWindow):
#     def __init__(self):
#         super().__init__()
#         self.setGeometry(700,300,500,500)
#         self.setWindowTitle("The Fire Blue")
#         self.setWindowIcon(QIcon("fireblue.jpg"))

#         label = QLabel(self)
#         label.setGeometry(0,0,250,250)

#         pixmap = QPixmap("fireblue.jpg")
#         label.setPixmap(pixmap)

#         label.setScaledContents(True)

#         label.setGeometry((self.width() - label.width()) // 2,
#                           (self.height() - label.height()) // 2,
#                            label.width(),
#                            label.height())

# def main():
#     app = QApplication(sys.argv)
#     window = MainWindow()
#     window.show()
#     sys.exit(app.exec_())

# if __name__ == "__main__":
#     main()