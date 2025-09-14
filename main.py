import speech_recognition as sr
import webbrowser
import requests
import json
import os
import pygame
from gtts import gTTS
import musicLibrary
from dotenv import load_dotenv

# Gemini API Configuration
API_KEY = os.getenv("API_KEY")
URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={API_KEY}"

headers = {
    "Content-Type": "application/json"
}

recognizer = sr.Recognizer()
newsapi = os.getenv("newsapi")

# Dictionary to store file and folder paths
file_paths = {
    "downloads": r"C:\Users\Ayush\Downloads",
    "documents": r"D:\doc",
    "desktop": r"C:\Users\ayush\OneDrive\Desktop",
    "music": r"D:\aud",
    "pictures": r"C:\Users\ayush\OneDrive\Pictures",
    "videos": r"D:\3rd sem",
    "photo": r"D:\WhatsApp Image 2024-12-03 at 08.53.41_d9c9cdcb.jpg",
    "project": r"C:\Users\Ayush\Desktop\MyProject",
    "whatsapp":r"C:\Users\ayush\OneDrive\Desktop\WhatsApp.lnk"
}

def speak(text):
    tts = gTTS(text)
    tts.save('temp.mp3') 

    pygame.mixer.init()
    pygame.mixer.music.load('temp.mp3')
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    
    pygame.mixer.music.unload()
    os.remove("temp.mp3")

def ask_gemini(question):
    """ Sends a question to Google Gemini API and returns the response. """
    data = {
        "contents": [{
            "parts": [{"text": question}]
        }]
    }
    response = requests.post(URL, headers=headers, json=data)
    
    if response.status_code == 200:
        try:
            return response.json()["candidates"][0]["content"]["parts"][0]["text"]
        except (KeyError, IndexError):
            return "Unexpected response format from Gemini API."
    else:
        return f"Error: {response.status_code}, {response.text}"

def processCommand(c):
    c = c.lower()

    if "open google" in c:
        webbrowser.open("https://google.com")
    elif "open facebook" in c:
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c:
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c:
        webbrowser.open("https://linkedin.com")
    elif c.startswith("play"):
        song = c.split(" ")[1]
        link = musicLibrary.music.get(song, None)
        if link:
            webbrowser.open(link)
        else:
            speak("Sorry, I couldn't find that song.")
    elif "news" in c:
        try:
            r = requests.get(f"https://newsapi.org/v2/everything?q=India&apiKey={newsapi}")
            if r.status_code == 200:
                data = r.json()
                articles = data.get('articles', [])
                if articles:
                    speak("Here are the top news headlines.")
                    for article in articles[:5]:
                        speak(article['title'])
                else:
                    speak("Sorry, I couldn't find any news at the moment.")
            else:
                speak("Error fetching news. Please check your API key or internet connection.")
        except Exception as e:
            speak("There was an error fetching the news.")
            print(f"Error fetching news: {e}")

    # Open files and folders
    elif c.startswith("open"):
        item = c.replace("open ", "").strip()
        if item in file_paths:
            os.startfile(file_paths[item])
            speak(f"Opening {item}")
        else:
            speak("Sorry, I couldn't find that file or folder.")

    else:
        response = ask_gemini(c)
        speak(response)

if __name__ == "__main__":
    speak("Initializing vikram....")
    while True:
        r = sr.Recognizer()
        print("Recognizing...")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=2, phrase_time_limit=1)
            word = r.recognize_google(audio)
            if word.lower() == "vikram":
                speak("Yes Ayush")
                with sr.Microphone() as source:
                    print("Vikram Active...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                    processCommand(command)
        except Exception as e:
            print(f"Error: {e}")  