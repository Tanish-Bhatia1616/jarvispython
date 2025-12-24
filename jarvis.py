import pyttsx3
import speech_recognition as sr
import datetime
import webbrowser
import pyjokes

def sptext():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listning.....")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
        try:
            print("Recognizing....")
            data = recognizer.recognize_google(audio)
            return data
            print(data)
        except sr.UnknownValueError:
            print("Not Understand")

def speechtotext(x):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice',voices[0].id)
    rate  = engine.getProperty('rate')
    engine.setProperty('rate',140)
    engine.say(x)
    engine.runAndWait()
#speechtotext("")
if __name__ == '__main__': 
    while True:
        data1= sptext()
        if data1:
            data1 = data1.lower()
        else:
            print("No valid input detected")
            speechtotext("please provide valid input") 

        if "your name" in data1:
            name = 'my name is jarvis'
            speechtotext(name)
        elif "old are you" in data1:
            age = 'i am one day old'
            speechtotext(age)

        elif "created you" in data1:
            creater = 'my creater is tanish'
            speechtotext(creater)
            
        elif 'time' in data1:
            time = datetime.datetime.now().strftime("%I%M%p")
            speechtotext(time)
        
        elif 'syllabus' in data1:
            speechtotext('opening syllabus')
            webbrowser.open('file:///C:/Users/Hp/Downloads/2023-20241005BC5017%20(2).pdf')

        elif 'youtube' in data1:
            speechtotext("opening youtube")
            webbrowser.open("https://www.youtube.com/")

        elif 'leetcode' in data1:
            webbrowser.open("https://leetcode.com/")
        
        elif 'canva' in data1:
            speechtotext('opening canva')
            webbrowser.open("https://www.canva.com/")

        elif 'linkedin' in data1:
            speechtotext('opening linkedin')
            webbrowser.open("https://www.linkedin.com/")

        elif 'python' in data1:
            speechtotext('opening file')
            webbrowser.open("https://www.youtube.com/watch?v=N-iO1tDmP1A&t=3533s")

        elif 'instagram' in data1:
            speechtotext('opening instagram')
            webbrowser.open("https://www.instagram.com/")

        elif 'whatsapp' in data1:
            speechtotext('opening whatsapp')
            webbrowser.open("https://web.whatsapp.com/")
    
            
        elif "joke" in data1:
            joke1 = pyjokes.get_joke(language='en',category='neutral')
            print(joke1)
            speechtotext(joke1)