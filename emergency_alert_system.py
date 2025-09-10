# Import necessary libraries
import time

# Function to send an alert
def send_alert(location, description):
    print(f"🚨 EMERGENCY ALERT 🚨")
    print(f"Location: {location}")
    print(f"Description: {description}")
    print("Authorities have been notified. Stay safe!")
    print("Sending alert to parents and staff...")
    time.sleep(2)
    print("Alert sent successfully!")

# Function to simulate monitoring
def monitor_school():
    print("Monitoring school premises for unusual activities...")
    time.sleep(3)
    # Simulated detection of an emergency
    emergency_detected = True
    if emergency_detected:
        location = "Main Gate"
        description = "Suspicious activity detected near the main gate."
        send_alert(location, description)

# Main function
if __name__ == "__main__":
    monitor_school()
