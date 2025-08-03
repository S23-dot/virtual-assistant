import datetime
import os
import subprocess
import webbrowser
from task_manager import add_task, get_tasks
from voice_module import speak

def respond(command):
    command = command.lower()
    if "time" in command:
        now = datetime.datetime.now().strftime("%H:%M:%S")
        speak(f"The current time is {now}")
    elif "date" in command:
        today = datetime.date.today().strftime("%B %d, %Y")
        speak(f"Today's date is {today}")
    elif "add task" in command or "remind me" in command:
        task = command.replace("add task", "").replace("remind me", "").strip()
        if task:
            add_task(task)
            speak("Task added.")
        else:
            speak("Please specify the task.")
    elif "show tasks" in command or "list tasks" in command:
        tasks = get_tasks()
        if tasks:
            speak("Here are your tasks:")
            for task in tasks:
                speak(task.strip())
        else:
            speak("You have no tasks.")
    elif "what is ai" in command:
        speak("Artificial Intelligence is the simulation of human intelligence in machines that are programmed to think and learn.")
    elif "open chrome" in command:
        path = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
        if os.path.exists(path):
            os.startfile(path)
            speak("Opening Chrome.")
        else:
            speak("Chrome not found.")
    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube.")
    elif "open calculator" in command:
        subprocess.Popen("calc.exe")
        speak("Opening Calculator.")
    elif "play music" in command:
        music_path = r"D:\yt\bottle decoration\0624 (2)\0624 (2).MP3"
        if os.path.exists(music_path):
            os.startfile(music_path)
            speak("Playing music.")
        else:
            speak("Music file not found.")
    elif "exit" in command or "bye" in command:
        speak("Goodbye! Have a productive day.")
        return False
    else:
        speak("Sorry, I didn't understand that.")
    return True

def main():
    speak("Hello! I am your virtual assistant. How can I help you?")
    while True:
        command = input("You: ")
        if not respond(command):
            break

if __name__ == "__main__":
    main()








