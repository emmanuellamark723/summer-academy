# Load known images
image_of_person = face_recognition.load_image_file("person.jpg")
person_encoding = face_recognition.face_encodings(image_of_person)[0]

# Store encodings and names
known_face_encodings = [person_encoding]
known_face_names = ["Person Name"]
