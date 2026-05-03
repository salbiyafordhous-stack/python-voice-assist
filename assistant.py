import speech_recognition 
import pyttsx3
import datetime
import webbrowser

# 🔊 Initialize speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 170)

def speak(text):
    print("AI:", text)
    try:
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print("Speech error:", e)

# 🎤 Listen function (SAFE)
def listen():
    r = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("🎤 Listening...")
            r.adjust_for_ambient_noise(source, duration=1)
            audio = r.listen(source, timeout=5, phrase_time_limit=5)

        try:
            command = r.recognize_google(audio)
            print("You:", command)
            return command.lower()

        except sr.UnknownValueError:
            speak("I didn't understand, please repeat.")
            return ""

        except sr.RequestError:
            speak("Network error.")
            return ""

    except sr.WaitTimeoutError:
        print("No speech detected.")
        return ""

    except OSError:
        speak("Microphone not found.")
        return ""

# 🤖 Assistant logic
def run():
    speak("Assistant started. How can I help you?")

    while True:
        command = listen()

        if not command:
            continue

        if "hello" in command:
            speak("Hello! Nice to meet you.")

        elif "time" in command:
            time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The time is {time}")

        elif "open youtube" in command:
            speak("Opening YouTube")
            webbrowser.open("https://youtube.com")

        elif "open google" in command:
            speak("Opening Google")
            webbrowser.open("https://google.com")

        elif "exit" in command or "stop" in command:
            speak("Goodbye!")
            break

        else:
            speak("I don't know that yet, but I am learning.")

# 🚀 Run safely
if __name__ == "__main__":
    try:
        run()
    except KeyboardInterrupt:
        print("\nStopped by user")