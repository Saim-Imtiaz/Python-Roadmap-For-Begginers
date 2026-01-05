import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests

recognizer = sr.Recognizer()
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)

def speak(text) :
    engine.say(text)
    engine.runAndWait()

def processCommand(cmd) :
    if "open google" in cmd.lower() :
        webbrowser.open("https://google.com")

    elif "open youtube" in cmd.lower() :
        webbrowser.open("https://youtube.com")

    elif "open facebook" in cmd.lower() :
        webbrowser.open("https://facebook.com")

    elif cmd.lower().startswith("play") :
        song = cmd.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)

    elif "news" in cmd.lower() :
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey=54b4b07dc33649578d2fe9365f29edac")
        if r.status_code == 200 :
            data = r.json()
            articles = data.get('articles', [])

            for article in articles :
                speak(article['title'])

        

if __name__ == "__main__" :
    speak("initializing jarvis....")
    while True :
        #Listen for the wake word "Jarvis"
        # obtain audio from the microphone

        r = sr.Recognizer()
        

        # recognize speech using google
        
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=2, phrase_time_limit=1)
            print("Recognizing...")
            wake_word = r.recognize_google(audio)
            if (wake_word.lower() == "jarvis") :
                speak("Yes sir")

                # Now listen for command
                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                    processCommand(command)

        except Exception as e:
            print("Error; {0}".format(e))
