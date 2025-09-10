import cv2

camera = cv2.VideoCapture(0)
fourcc = cv2.VideoWriter_fourcc(*'XVID')  # Codec for saving video
out = cv2.VideoWriter('output.avi', fourcc, 20.0, (640, 480))

while True:
    ret, frame = camera.read()
    if not ret:
        break

    # Write the frame to the output file
    out.write(frame)

    # Display the video feed
    cv2.imshow("CCTV Camera Feed", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
out.release()
cv2.destroyAllWindows()
