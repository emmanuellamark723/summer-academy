import cv2
import face_recognition

# Load known faces (replace with your own images/names)
# Example:
# image_of_person = face_recognition.load_image_file("person.jpg")
# encoding_of_person = face_recognition.face_encodings(image_of_person)[0]
# known_face_encodings = [encoding_of_person]
# known_face_names = ["Person Name"]

known_face_encodings = []  # placeholder
known_face_names = []      # placeholder

# Initialize webcam
video_capture = cv2.VideoCapture(0)

if not video_capture.isOpened():
    print("Error: Could not access the webcam.")
    exit()

while True:
    # Capture frame-by-frame
    ret, frame = video_capture.read()
    if not ret:
        print("Error: Failed to capture frame.")
        break

    # Convert frame to RGB (OpenCV uses BGR by default)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Find all face locations and encodings
    face_locations = face_recognition.face_locations(rgb_frame)
    face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

    # Loop through detected faces
    for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):
        name = "Unknown"

        if known_face_encodings:  # Only compare if we have known faces
            matches = face_recognition.compare_faces(known_face_encodings, face_encoding)

            # Use the first match found
            if True in matches:
                first_match_index = matches.index(True)
                name = known_face_names[first_match_index]

        # Draw a rectangle around the face
        cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
        cv2.putText(frame, name, (left, top - 10), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)

    # Display the resulting frame
    cv2.imshow('Video', frame)

    # Break the loop with 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the webcam and close windows
video_capture.release()
cv2.destroyAllWindows()
