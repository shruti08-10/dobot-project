import cv2

# Read image
image = cv2.imread("captured_image.jpg")

# Convert BGR to HSV
hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

# Show both images
cv2.imshow("Original Image", image)
cv2.imshow("HSV Image", hsv)

cv2.waitKey(0)
cv2.destroyAllWindows()