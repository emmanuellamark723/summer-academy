import cv2

# Initialize the video capture (0 for default webcam, or provide an IP camera URL)
camera = cv2.VideoCapture(0)  # Replace '0' with your IP camera URL if needed

if not camera.isOpened():
    print("Error: Unable to access the camera.")
    exit()

print("Press 'q' to exit the CCTV system.")

while True:
    # Capture frame-by-frame
    ret, frame = camera.read()
    
    if not ret:
        print("Error: Unable to read from the camera.")
        break

    # Display the video feed
    cv2.imshow("CCTV Camera Feed", frame)

    # Exit the loop when 'q' is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the camera and close all OpenCV windows
camera.release()
cv2.destroyAllWindows()

