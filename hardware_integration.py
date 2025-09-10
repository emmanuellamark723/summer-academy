import serial

# Connect to Arduino
arduino = serial.serial(port='COM3', baudrate=9600, timeout=1)

def read_pulse():
    data = arduino.readline().decode('utf-8').strip()
    if data:
        return int(data)
    return None

pulse_rate = read_pulse()
print(f"Pulse Rate: {pulse_rate}")
