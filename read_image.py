import cv2

# Read the image
image = cv2.imread("captured_image.jpg")

# Display the image
cv2.imshow("Captured Image", image)

# Wait until a key is pressed
cv2.waitKey(0)

# Close the window
cv2.destroyAllWindows()