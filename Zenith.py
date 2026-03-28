#THIS IS REARRANGED ACC TO AVI UPADHAYA


import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia
import webbrowser
import os
import os.path
import sys
import pyjokes
import pyautogui
import time
import pywhatkit
import speedtest 
import keyboard
import requests

engine = pyttsx3.init('sapi5')
voices= engine.getProperty('voices') 
engine.setProperty('voice', voices[1].id)
engine.setProperty('rate',190)




def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def wishme():
    hour = int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak("good morning sir")
    elif hour>=12 and hour<17:
        speak("Good After Noon Sir")
    elif hour>=17 and hour<21:
        speak("good evening sir")
    else:
        speak("u should sleep soon sir")
    strTime = datetime.datetime.now().strftime("%H:%M")
    speak(f" the time is {strTime}")
    speak("I'm Jarvis. How may i help you")

def whatsapp():
    speak("To whome sir?")
    name = takeCommand()
    
    if 'dad' in name:
        speak("What should i type")
        msg = takeCommand()
        speak("Tell me time in hour")
        hour = int(takeCommand())
        speak("now in minutes")
        min = int(takeCommand())
        pywhatkit.sendwhatmsg("+918699302284", msg, hour, min, 10)
        speak("Sending sir!")
    
    elif 'isha' in name:
        speak("What should i type")
        msg = takeCommand()
        speak("Tell me time in hour")
        hour = int(takeCommand())
        speak("now in minutes")
        min = int(takeCommand())
        pywhatkit.sendwhatmsg("+918872446221", msg, hour, min, 10)
        speak("Sent sir!")
        
    elif 'bongi' in name:
        speak("What should i type")
        msg = takeCommand()
        speak("Tell me time in hour")
        hour = int(takeCommand())
        speak("now in minutes")
        min = int(takeCommand())
        pywhatkit.sendwhatmsg("+919779181318", msg, hour, min, 10)
        speak("Sent sir!")
    
    elif 'mum' in name:
        speak("What should i type")
        msg = takeCommand()
        speak("Tell me time in hour")
        hour = int(takeCommand())
        speak("now in minutes")
        min = int(takeCommand())
        pywhatkit.sendwhatmsg("+919877604068", msg, hour, min, 10)
        speak("Sent sir!")

def switchtab():  #NOT WORKING
    pyautogui.keyDown('alt')
    time.sleep(0.5)
    pyautogui.press('tab')
    time.sleep(0.5)
    pyautogui.press('tab')
    pyautogui.keyUp('alt')

def taskexecution():
    wishme()
    while True:
    #if 1:
        #ONN / OFF
        query = takeCommand()
        
        if 'wake up' in query:
            takeCommand()
        
    #LAPTOP POWER COMMANDS

        elif "shut down" in query:
            speak("Okay sir, I'm ready to work again any time")
            os.system("shutdown /r /t 5")
        
        elif "restart" in query:
            speak("okay restarting the system sir")
            os.system("shutdown /r /t 5")
            
        elif "sleep the system" in query:
            speak("u can wake me up any time sir, justy a click")
            os.system("rundll32.exe powerprof.dll,SetSuspendState 0,1,0")
        
    #STOP JARVIS
        elif 'sleep' in query:
            speak(" Okay sir, you can call me anytime")
            break
        
    #SWITCHING WINDOW  NOT WORKING
        elif 'switch Window' in query:
            pyautogui.keyDown('alt')
            time.sleep(0.5)
            pyautogui.press('tab')
            time.sleep(0.5)
            pyautogui.press('tab')
            pyautogui.keyUp('alt')
        
    #FUN AND CONVO
        #JOKE
        elif "tell me a joke" in query:
            joke = pyjokes.get_joke()
            print(joke)
            speak(joke)
        elif "bad joke" in query:
            speak("Learning from u")
        elif "lame joke" in query:
            speak("Learning from u")
        elif "next joke" in query:
            joke = pyjokes.get_joke()
            print(joke)
            speak(joke)
        elif "one more" in query:
            joke = pyjokes.get_joke()
            print(joke)
            speak(joke)
    
        elif 'thanks jarvis' in query:
            speak("always available sir")

    #web activities
        elif "location" in query:
            try:
                speak("let me check sir")
                ipAdd = requests.get('https://api.ipify.org').text
                url = 'https://get.geojs.io/v1/ip/geo/'+ipAdd+'.json'
                geo_requests = requests.get(url)
                geo_data = geo_requests.json()
                city = geo_data['city']
                region = geo_data['region']
                country = geo_data['country']
                speak("you r currently in")
                speak(city)
                speak(region)
                speak(country)
            except:
                speak("check ur network connection please")
        
        elif 'whatsapp message' in query:
            whatsapp()
        
        elif "speed test" in query:  #NOT WORKING
            import speedtest
            st = speedtest.Speedtest()
            dl = st.download() 
            up = st.upload
            speak(f"Sir we have {dl} bit per second downloading speend and {up} bit per second upload speed")
        
        elif 'wikipedia' in query:
            speak('searching Wikipedia')
            query = query.replace("who is","")
            query = query.replace("according to wikipedia","")
            results = wikipedia.summary(query, sentences=2)
            speak("According to wikipedia")
            print(results)
            speak(results)
            
                
        elif 'search youtube' in query:
            query = query.replace("search youtube for", "")
            speak("searching")
            webbrowser.open('www.youtube.com/results?search_query=' + query)

        elif "open youtube" in query:
            speak("opeining youtube")
            webbrowser.open("youtube.com")
            
        elif 'show gmail' in query:
            speak("opeining mail")
            webbrowser.open("https://mail.google.com/mail/u/0/#inbox")
            
        elif 'open gmail' in query:
            speak("opeining mail")
            webbrowser.open("https://mail.google.com/mail/u/0/#inbox")
            
        elif 'search google' in query:
            query = query.replace("search google for", "")
            speak("searching google")
            webbrowser.open('www.google.co.in/search?q=' + query)
            
        elif 'open google and search' in query:
            query = query.replace("open google and search", "")
            speak("searching google")
            webbrowser.open('www.google.co.in/search?q=' + query)

        elif 'search' 'on google' in query:
            query = query.replace("search" and "on google", "")
            speak("searching google")
            webbrowser.open('www.google.co.in/search?q=' + query)
            
        elif 'search instagram' in query:
            query = query.replace("search instagram for", "")
            speak("searching on insta")
            webbrowser.open('instagram.com/' +query)
        
        elif 'open instagram' in query:
            speak("opeining insta")
            webbrowser.open("instagram.com")
            
        elif 'cracked games' in query:
            speak("opening steamunlocked")
            webbrowser.open("steamunlocked.net")
            
        elif 'new movies' in query:
            speak("opeining moviesverse")
            webbrowser.open("moviesverse.org")
            
        elif 'torrents' in query:
            speak("opeining torrents site")
            webbrowser.open("1377x.is")

        elif 'liked videos' in query:
            speak("opeining your liked videos")
            webbrowser.open("https://www.youtube.com/playlist?list=LL")
            
        elif 'library' in query:
            speak("opeining your library")
            webbrowser.open("https://www.youtube.com/feed/library")

        elif 'search music for' in query:
            query = query.replace("search music for", "")
            speak("searching on music")
            webbrowser.open('music.youtube.com/search?q=' +query)

        elif 'music' in query:
            speak("opeining youtube music")
            webbrowser.open("music.youtube.com")

        elif 'liked songs' in query:
            speak("opeining youtube music")
            webbrowser.open("https://music.youtube.com/playlist?list=LMa")

        elif 'my channel' in query:
            speak("showing your channel")
            webbrowser.open("https://www.youtube.com/channel/UCM5_yV7agj3k_bhcdHMKe8g")

        elif 'google photos'in query:
            speak("showing your photos")
            webbrowser.open("photos.google.com")

        elif 'my website' in query:
            speak("showing your web site")
            webbrowser.open("https://qq6ddlrp2r9wxhpygqjzsa-on.drv.tw/www.mypge/homepage.html")

        elif 'open whatsapp'in query:
            speak("showing ur messages")
            webbrowser.open("web.whatsapp.com")

        elif 'the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"Sir, the time is {strTime}")

    #LAUNCHING AND CLOSING APPS

        elif 'open vs code'in query:
            speak("ok sir")
            codePath= "C:\\Users\\kunal\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
            os.startfile(codePath)
        
        elif 'play need for speed'in query:
            speak("ok sir")
            nfsPath= "C:\\games\\Need for Speed - Payback\\NeedForSpeedPayback.exe"
            os.startfile(nfsPath)

        elif 'open premiere' in query:
            speak("ok sir")
            proPath= "C:\\Program Files\\Adobe\\Adobe Premiere Pro CC 2019\\Adobe Premiere Pro.exe"
            os.startfile(proPath)

        elif "photoshop" in query:
            speak("ok sir")
            shopPath= "C:\\Program Files\\Adobe\\Adobe Photoshop 2020\\photoshop.exe"
            os.startfile(shopPath)

        elif 'open minecraft' in query:
            speak("opeing blocks game")
            mncPath= "C:\\Users\\kunal\\AppData\\Roaming\\.minecraft\\TLauncher.exe"
            os.startfile(mncPath)

        elif 'open notepad' in query:
            speak("ok sir")
            npdPath= "C:\\Windows\\system32\\notepad.exe"
            os.startfile(npdPath)

        elif 'open paint' in query:
            speak("just a second")
            pntPath= "C:\\Windows\\system32\mspaint.exe"
            os.startfile(pntPath)

        elif 'open edge' in query:
            speak("i can google things for u too")
            edgPath= "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe"
            os.startfile(edgPath)

        elif 'open o b s' in query:
            speak("opening OBS")
            obsPath= "C:\\Program Files\\obs-studio\\bin\\64bit\\obs64.exe"
            os.startfile(obsPath)


    #WINDOWS TASKS
        elif "show downloads" in query:
            speak("ok sir")
            dwnPath= "C:\\Users\\kunal\\Downloads"
            os.startfile(dwnPath)

        elif "close downloads" in query:  #NOT WORKING
            speak("Closing Downloads folder")
            os.system("taskkill/C:\\Users\\kunal\\Downloads")

        elif "date sheet" in query:   #NOT WORKING
            speak("opeing sir")
            dtsPath= "C:\\Users\\kunal\\Desktop\\datesheet"
            os.startfile(dtsPath)

def takeCommand():
    
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 0.7
        audio = r.listen(source)
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language = 'en-us')
        print(f"User said:- {query}\n")
    except Exception as e:
        print("Say that again pls....")
        return "None"
    query= query.lower()
    return query


if __name__=="__main__":
    while True:
        permission = takeCommand()
        if "wake up" in permission:
            taskexecution()
            
        elif "exit" in permission:
            sys.exit()