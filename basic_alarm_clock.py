import datetime
import time
from playsound import playsound

def set_alarm(alarm_time):
    print(f"Alarm set for {alarm_time}. Waiting...")
    while True:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        if current_time == alarm_time:
            print("Wake up! It's time!")
            playsound('alarm_sound.mp3')  # Replace with the path to your alarm sound file
            break
        time.sleep(1)

# Example usage
alarm_time = input("Enter the alarm time in HH:MM:SS format: ")
set_alarm(alarm_time)
