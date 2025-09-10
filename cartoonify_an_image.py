import cv2
import numpy as np

def cartoonify_image(image_path, output_path):
    # Read the image
    img = cv2.imread(image_path)
    if img is None:
        print("Error: Image not found!")
        return

    # Resize the image for better processing
    img = cv2.resize(img, (800, 800))

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Apply median blur to reduce noise
    gray_blur = cv2.medianBlur(gray, 7)

    # Detect edges using adaptive thresholding
    edges = cv2.adaptiveThreshold(
        gray_blur, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 9, 9
    )

    # Apply bilateral filter to smooth colors
    color = cv2.bilateralFilter(img, 9, 300, 300)

    # Combine edges and smoothed colors
    cartoon = cv2.bitwise_and(color, color, mask=edges)

    # Save and display the cartoonified image
    cv2.imwrite(output_path, cartoon)
    print(f"Cartoonified image saved at: {output_path}")

    # Display the result
    cv2.imshow("Cartoonified Image", cartoon)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# Example usage
cartoonify_image(input("image"), "cartoonified_image.jpg")
