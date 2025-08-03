from gtts import gTTS
from playsound import playsound
import os
import uuid

def speak(text):
    print("AI Assistant:", text)
    tts = gTTS(text=text, lang='en')
    filename = f"voice_{uuid.uuid4()}.mp3"
    tts.save(filename)
    playsound(filename)
    os.remove(filename)





