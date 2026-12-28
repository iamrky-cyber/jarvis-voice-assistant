try:
    import pywhatkit
except Exception as e:
    pass

import pyttsx3
import speech_recognition as sr
import datetime as dt
import os
import cv2
import random
from requests import get
import wikipedia
import webbrowser
import PyPDF2  
import smtplib
import pyjokes
import pyautogui
import time
import urllib.request
import numpy as np
import requests
import sys
from bs4 import BeautifulSoup
# NOT IN USE (kept for later): "how to" answers, see the block near the end
# from pywikihow import search_wikihow
from PyQt5 import QtWidgets, QtCore, QtGui
from PyQt5.QtCore import QTimer, QTime, QDate, Qt
from PyQt5.QtGui import QMovie
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *
from difflib import get_close_matches
import json
import pythoncom
import win32com.client
from random import choice

'''user created module'''
from jarvisUi import Ui_jarvisUi
from splash_screen import Ui_SplashScreen
import math_function
# NOT IN USE (kept for later): voice games in game.py. To enable, install playsound, Pillow and pynput,
# then uncomment this import and the "game" block below.
# import game
import whatsapp
##################################################################################################################################################
'''global variable used'''
status = ''
screen1 = 'Welcome please say "HELLO" or "WAKE UP" to continue'
screen = ''
counter = 0
# chrome_path = 'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe %s'

###################################################################################################################################################
# NOT IN USE (kept for later): old pyttsx3 voice setup, replaced by Windows SAPI in speak()
# engine = pyttsx3.init('sapi5')
# voices = engine.getProperty('voices')
# engine.setProperty('voice', voices[0].id)

''' text to speech'''
def speak(audio):
    global screen
    screen = audio
    pythoncom.CoInitialize()
    voice = win32com.client.Dispatch("SAPI.SpVoice")
    voice.Speak(str(audio))

'''to wish'''
def wishMe():
    global screen
    hour = dt.datetime.now().hour
    strTime = dt.datetime.now().strftime("%I:%M %p")
    # date = dt.datetime.today()
    # speak(date)
    # print(hour)
    if hour>=0 and hour<12:
        speak(f'Good morning sir. Its {strTime}')
    elif hour>=12 and hour<18:
        speak(f'Good afternoon sir. Its {strTime}')
    else:
        speak(f'Good evening sir. Its {strTime}')
    # NOT IN USE (kept for later): speak the local temperature at startup
    # weather()
    speak('I am Jarvis your virtual assistant. Please tell me how may I help you.')

# NOT IN USE (kept for later): its call in wishMe() is commented out
def weather():
    global screen
    try:
        # city = 'none'
        ipAdd = requests.get('https://api.ipify.org').text
        # print(ipAdd)
        url = 'https://get.geojs.io/v1/ip/geo/'+ipAdd+'.json'
        geo_requests = requests.get(url)
        geo_data = geo_requests.json()
        city = geo_data['city']
        search = f'temperature in {city}'
        url = f'https://www.google.com/search?q={search}'
        r = requests.get(url)
        data = BeautifulSoup(r.text, 'html.parser')
        temp = data.find("div", class_='BNeawe').text
        # screen = f'temperature is {temp}'
        speak(f'temperature is {temp}')
    except Exception as e:
        # print(e)
        pass

'''pdf reader'''
def pdf_reader():
    path = os.getenv('JARVIS_PDF', 'book.pdf')
    if not os.path.exists(path):
        speak('I could not find a PDF to read')
        return
    pdf = PyPDF2.PdfReader(path)
    speak(f'Total number of pages in this book is {len(pdf.pages)}')
    speak('Please enter the page number i have to read')
    pg = int(input("Please enter the page number: "))
    speak(pdf.pages[pg - 1].extract_text())

'''chatting'''
def reply(query):
    data = json.load(open('extrafiles/NormalChat.json', encoding='utf-8'))
    if query in data:
        response = data[query]
    else:
        query = get_close_matches(query, data.keys(), n=2, cutoff=0.6)
        if len(query) == 0:
            return "None"
        return choice(data[query[0]])
    return choice(response)

'''language translate'''
def lang_translate(text,language):
    from googletrans import Translator, LANGUAGES
    if language in LANGUAGES.values():
        translator = Translator()
        result = translator.translate(text, src='en', dest=language)
        return result
    else:
        return "None"

def chat(text):
    # dt = DateTime()
    hour = dt.datetime.now().hour
    strTime = dt.datetime.now().strftime("%I:%M %p")
    strdate = dt.datetime.now().strftime("%A %d%B %Y")
    result = ""
    if isContain(text, ['good']):
        if hour >= 0 and hour < 12:
            speak('Good morning sir.')
        elif hour >= 12 and hour < 18:
            speak('Good afternoon sir.')
        else:
            speak('Good evening sir.')
    elif isContain(text, ['time']):
        result = "Current Time is: " + strTime
    elif isContain(text, ['date','today','day','month']):
        result = strdate
    return result

'''send email'''
def sendEmail(to, content):
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.ehlo()
    server.starttls()
    user = os.environ['JARVIS_EMAIL']
    server.login(user, os.environ['JARVIS_EMAIL_PASSWORD'])
    server.sendmail(user, to, content)
    server.close()

def isContain(txt, lst):
    for word in lst:
        if word in txt:
            return True
    return False

'''to get the news'''
def news():
    global screen
    key = os.getenv('NEWS_API_KEY')
    if not key:
        speak('News is not set up')
        return
    main_url = f'https://newsapi.org/v2/top-headlines?sources=techcrunch&apiKey={key}'

    main_page = requests.get(main_url).json()
    # print(main_page)
    articles = main_page["articles"]
    # print(articles)
    head = []
    day=['first','second','third','forth','fifth']
    for ar in articles:
        head.append(ar["title"])
    for i in range(len(day)):
        screen = f"todays {day[i]} news is: {head[i]}"
        speak(f"todays {day[i]} news is: {head[i]}")
    speak("thats all for today")

class MainThread(QThread):
    def __init__(self):
        super(MainThread,self).__init__()

    def run(self):
        global screen1
        # speak('Welcome please say "HELLO" or "WAKE UP" to continue')
        # cx = os.system(f"python -c \"import Tkinter_01; Tkinter_01.data_check('{name}')\"")
        # self.TaskExecution()
        while True:
            self.query = self.takecommand()
            if 'wake up' in self.query or 'hello' in self.query:
                screen1 = 'Ask me anything, or say "bye" to stop'
                self.TaskExecution()
                screen1='Please say "HELLO" or "WAKE UP" to continue'

    '''speech to text'''
    def takecommand(self):
        global status, screen
        r = sr.Recognizer()
        with sr.Microphone() as source:
            status = 'Calibrating...'
            r.adjust_for_ambient_noise(source, duration=0.5)
            status = 'Listening...'
            r.pause_threshold = 1
            audio = r.listen(source)
        try:
            status = 'Recognizing...'
            query = r.recognize_google(audio,language='en-in')
            screen = f'User said:{query}'
            status = 'Processing...'
            # print(screen)
        except Exception as e:
            # print(e)
            if 'connection failed' in str(e):
                speak('Your system is offline')
            else:
                speak('Say that again please...')
            return 'none'
        query = query.lower()
        return query

    '''main program start executing here'''
    def TaskExecution(self):
        global screen, screen1
        wishMe()
        while True:
        # if 1:
            self.query = self.takecommand()

            '''logic building for task'''

            if isContain(self.query, ['solve', 'value of', 'math']):
                speak('Sir what calculation you want to perform')
                text = self.takecommand()
                try:
                    speak(('Result is: ' + math_function.perform(text)))
                except Exception as e:
                    speak('Sorry sir not able to caculate')
                    pass

            elif "translate" in self.query:
                speak("What do you want to translate?")
                sentence = self.takecommand()
                speak("Which langauage to translate ?")
                langauage = self.takecommand()
                try:
                    result = lang_translate(sentence, langauage)
                    if result == "None":
                        speak("This language doesn't exist")
                    elif langauage == "hindi":
                        speak(f"In Hindi you would say: {result.pronunciation}")
                    else:
                        speak(result.text)
                except Exception as e:
                    print(e)
                    speak('Translation is not set up yet')

            # NOT IN USE (kept for later): games
            # elif isContain(self.query, ['game']):
            #     speak("Which game do you want to play?")
            #     speak(game.showGames())
            #     text = self.takecommand()
            #     while text == 'none':
            #         speak("Didn't understand what you say?")
            #         text = self.takecommand()

            #     if isContain(text, ["don't", "no", "cancel", "back", "never"]):
            #         speak("No Problem sir. We'll play next time.")
            #     else:
            #         speak("Ok sir Let's Play " + text)
            #         game.play(text)
                    # os.system(f"python -c \"import game; game.play('{text}')\"")

            elif isContain(self.query, ['morning', 'evening', 'noon']) and 'good' in self.query:
                speak(chat("good"))

            elif isContain(self.query, ['time', 'date']):
                speak(chat(self.query))

            elif 'open notepad' in self.query:
                path = "C:\\Windows\\System32\\notepad.exe"
                os.startfile(path)

            elif 'close notepad' in self.query:
                speak('Closing notepad')
                os.system("taskkill /f /im notepad.exe")

            elif 'open command prompt' in self.query:
                os.system('start cmd')

            elif 'open camera' in self.query:
                screen1 = ('Press ESC to exit')
                cap = cv2.VideoCapture(0)
                while True:
                    check, frame = cap.read()
                    cv2.imshow('webcam', frame)
                    k = cv2.waitKey(50)
                    if k == 27:
                        break
                cap.release()
                screen1=''
                cv2.destroyAllWindows()

            # NOT IN USE (kept for later): play a random song, set music_dic to your folder
            # elif 'play music' in self.query:
            #     music_dic = ""
            #     songs = os.listdir(music_dic)
            #     rd = random.choice(songs)
            #     os.startfile(os.path.join(music_dic, rd))

            elif "ip address" in self.query:
                ip = get('https://api.ipify.org').text
                speak(f"your IP address is {ip}")

            elif 'wikipedia' in self.query:
                speak('searching wikipedia...')
                query = self.query.replace('wikipedia', '').strip()
                try:
                    results = wikipedia.summary(query, sentences=2, auto_suggest=False)
                    speak('according to wikipedia: ' + results)
                except Exception as e:
                    print(e)
                    speak('Sorry, I could not find that on Wikipedia.')

            elif 'open youtube' in self.query:
                pywhatkit.search("youtube.com")

            if 'open' in self.query and 'google' in self.query:
                pywhatkit.search('google.com')

            elif 'close' in self.query and isContain(self.query, ['google', 'chrome','youtube']):
                speak('Closing chrome')
                os.system("taskkill /f /im chrome.exe")

            elif 'search' in self.query and 'google' in self.query:
                speak("Sir what should I search")
                query = self.takecommand()
                if isContain(query, ['cancel','leave it','do not search']):
                    pass
                else:
                    pywhatkit.search(query)

            elif "whatsapp" in self.query:
                speak('Please tell the name to whom you want to send the message')
                name = self.takecommand()
                try:
                    cx = whatsapp.data_check(name)
                except Exception as e:
                    print(e)
                    speak('WhatsApp contacts are not set up')
                    continue
                # print(cx)
                if cx == None:
                    continue
                speak('Sure sir. what should I send')
                cn = self.takecommand()
                pywhatkit.sendwhatmsg_instantly(f"+91{cx}", f"{cn}")
                
            elif "mobile camera" in self.query:
                screen1 = 'Press Q to exit'
                URL = "http://YOUR_PHONE_IP:8080/shot.jpg"
                try:
                    while True:
                        img_arr = np.array(bytearray(urllib.request.urlopen(URL).read()), dtype = np.uint8)
                        img =  cv2.imdecode(img_arr, -1)
                        cv2.imshow('IPWebcam', img)
                        q = cv2.waitKey(1)
                        if q == ord("q"):
                            break
                    screen1=''
                    cv2.destroyAllWindows()
                except Exception as e:
                    # print(e)
                    pass

            elif isContain(self.query,['play','search']) and isContain(self.query, ['youtube']):
                speak('Sir which song I should play')
                cm = self.takecommand().lower()
                if isContain(cm, ['cancel','leave it','do not search']):
                    speak('No problem sir')
                    pass
                else:
                    pywhatkit.playonyt(f"{cm}")

            elif 'send email' in self.query:
                try:
                    speak("sure sir. What should i send?")
                    content = self.takecommand()
                    to = os.environ['JARVIS_EMAIL_TO']
                    sendEmail(to,content)
                    speak("Email has been send")
                except Exception as e:
                    #print(e)
                    speak("sorry sir I am not able to send the email. there seems some problem.")

            elif 'tell me a joke' in self.query:
                jokes = pyjokes.get_joke('en','all')
                screen = jokes
                speak(jokes)

            elif 'switch the window' in self.query:
                pyautogui.keyDown('alt')
                pyautogui.press('tab')
                time.sleep(1)
                pyautogui.keyUp('alt')

            elif 'tell me news' in self.query:
                speak('please wait fetching the latest news')
                news()

            elif 'where i am' in self.query or 'my location' in self.query:
                speak('Wait sir let me check')
                try:
                    ipAdd = requests.get('https://api.ipify.org').text
                    # print(ipAdd)
                    url = 'https://get.geojs.io/v1/ip/geo/'+ipAdd+'.json'
                    geo_requests = requests.get(url)
                    geo_data = geo_requests.json()
                    city = geo_data['city']
                    county = geo_data['country']
                    speak(f'Sir I am not sure, but we are in {city} city of {county} country')
                except Exception as e:
                    speak('sir I am not able to find where we are.')
                    pass

            elif 'instagram profile' in self.query or 'profile on instagram' in self.query:
                speak('Please enter user name correctly')
                name = input('Enter user name:\t')
                webbrowser.open(f'www.instagram.com/{name}')
                speak('sir here is the instagram profile of this account')

            elif 'take a screenshot' in self.query or 'take screenshot' in self.query:
                speak('Sir please tell me the name of screenshot file')
                name = self.takecommand().lower()
                speak('Sir please hold for few seconds, I am taking screenshot')
                time.sleep(3)
                img = pyautogui.screenshot()
                img.save(f'{name}.png')
                speak('I am done sir. The screenshot is saved in our main folder. Now I am ready for next command')

            elif 'read pdf' in self.query:
                pdf_reader()

            elif isContain(self.query, ['hide','visible']):
                # speak('Sir please tell me you want to hide this folder or make it visible for everyone')
                # condition = self.takecommand().lower()
                if 'hide' in self.query:
                    os.system("attrib +h /s /d")
                    speak('Sir all the file in this folder are hidden')

                elif 'visible' in self.query:
                    os.system("attrib -h /s /d")
                    speak('Sir all the file in this folder are visible for everyone')

                # elif 'leave it' in condition or 'leave for now' in condition:
                #     speak('Ok sir')

            # NOT IN USE (kept for later): "how to" answers using pywikihow
            # elif isContain(self.query, ['how', 'search']):
            #     try:
            #         if 'how' in self.query:
            #             # speak('sir please tell me what do you want to know')
            #             # how = self.takecommand()
            #             how_to = search_wikihow(query=self.query, max_results=1)
            #             assert len(how_to) == 1
            #             # how_to[0].print()
            #             speak(how_to[0].summary)
            #         else:
            #             results = wikipedia.summary(self.query, sentences=2)
            #             speak(results)
            #     except Exception as e:
            #         # print(e)
            #         pass
            #
            elif 'shutdown the system' in self.query:
                os.system("shutdown /s /t 5")

            # NOT IN USE (kept for later): restart and sleep commands
            # elif 'restart the system' in self.query:
            #     os.system("shutdown /r /t 5")

            # elif 'sleep the system' in self.query:
            #     os.system("rund1123.exe powrprof.dll,SetSuspendState 0,1,0")

            elif isContain(self.query, ['exit','bye','see you later','quit']):
                speak("Thank you for using me. I am always there for you. You can call me any time")
                break

            else:
                result = reply(self.query)
                if result != "None":
                    speak(result)


startExecution = MainThread()


'''Splash Screen'''
class SplashScreen(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_SplashScreen()
        self.ui.setupUi(self)

        '''Drop shadow effect'''
        self.shadow = QGraphicsDropShadowEffect(self)
        self.shadow.setBlurRadius(20)
        self.shadow.setXOffset(0)
        self.shadow.setYOffset(0)
        self.shadow.setColor(QColor(0,0,0,60))
        self.ui.dropShadowFrame.setGraphicsEffect(self.shadow)

        '''QTimer ==> start'''
        self.timer = QtCore.QTimer()
        self.timer.timeout.connect(self.progress)
        self.timer.start(35)

    def progress(self):
        global counter
        self.ui.progressBar.setValue(counter)
        '''close splash screen and open app'''
        if counter>100:
            self.timer.stop()
            '''show app'''
            self.jarvis = Main()
            self.jarvis.show()
            '''close splash screen'''
            self.close()
        counter+=1 


''' Main GUI '''
class Main(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_jarvisUi()
        self.ui.setupUi(self)
        self.ui.pushButton.clicked.connect(self.startTask)
        self.ui.pushButton_2.clicked.connect(self.close)

    def startTask(self):
        timer = QTimer(self)
        timer.timeout.connect(self.showTime)
        timer.start(60)
        startExecution.start()

    def showTime(self):
        current_time = QTime.currentTime()
        current_date = QDate.currentDate()
        label_time = current_time.toString('hh:mm:ss')
        label_date = current_date.toString(Qt.ISODate)
        self.ui.textBrowser.setText(screen)
        self.ui.textBrowser_2.setText(status)
        self.ui.textBrowser_3.setText(label_date)
        self.ui.textBrowser_4.setText(label_time)
        self.ui.textBrowser_5.setText(screen1)


app = QApplication(sys.argv)
loading = SplashScreen()
loading.show()
exit(app.exec_())