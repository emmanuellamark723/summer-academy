import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os
import sys
import google.generativeai as genai


# Initialize the text-to-speech engine
engine = pyttsx3
# engine.setProperty('rate', 150)  # Speed of speech
# engine.setProperty('volume', 0.9)  # Volume (0.0 to 1.0)

def speak(text: str):
    """Convert text to speech."""
    engine.speak(f"now {text}")
    # engine.say(text)
    # engine.runAndWait()

def listen():
    """Capture voice input from the user."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)
            command = recognizer.recognize_google(audio)
            print(f"You said: {command}")
            return command.lower()
        except sr.UnknownValueError:
            speak("Sorry, I didn't catch that. Could you repeat?")
            return None
        except sr.RequestError:
            speak("There seems to be an issue with the speech recognition service.")
            return None
        except sr.WaitTimeoutError:
            speak("Listening timed out.")
            return None

def respond_to_command(command: str):
    """Handle user commands."""
    if "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {current_time}")

    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "play music" in command:
        # Update this to your actual music folder
        music_dir = os.path.expanduser("~/Music")  
        if os.path.exists(music_dir):
            songs = os.listdir(music_dir)
            if songs:
                song_path = os.path.join(music_dir, songs[0])
                try:
                    if sys.platform == "win32":
                        os.startfile(song_path)
                    elif sys.platform == "darwin":  # macOS
                        os.system(f"open '{song_path}'")
                    else:  # Linux
                        os.system(f"xdg-open '{song_path}'")
                    speak("Playing music")
                except Exception as e:
                    speak("I couldn't play the music.")
                    print(f"Error: {e}")
            else:
                speak("No music files found in your directory.")
        else:
            speak("Music directory does not exist.")

    elif "exit" in command or "quit" in command:
        speak("Goodbye!")
        sys.exit()

    else:
        reponse = ai_model(command)
        speak(reponse)

def ai_model(prompt: str) ->str:
    # Configure the API key
    genai.configure(api_key="AIzaSyAjiPTxqMnTkvs_dK1yXOBlpKhqZIAen5c")
    # Create a GenerativeModel instance
    model = genai.GenerativeModel(model_name="gemini-2.5-flash")
    # Now you can use the model to generate content
    response = model.generate_content(f"Please provided answers to: {prompt}. use plane text not markdown. DO NOT REVEAL YOU ARE AND AI RESPONE WITH I AM ONLY YOU ASSISTANT")
    return response.text


# Main loop
if __name__ == "__main__":
    speak("Hello!, I am your assistant. How can I help you today?")
    while True:
        user_command = listen()
        if user_command:
            respond_to_command(user_command)

    


    # AIzaSyAjiPTxqMnTkvs_dK1yXOBlpKhqZIAen5c