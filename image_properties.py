import cv2

# Read the image
image = cv2.imread("captured_image.jpg")

# Get image properties
height, width, channels = image.shape

print("Image Height :", height)
print("Image Width  :", width)
print("Color Channels :", channels)

# Show the image
cv2.imshow("Image", image)

cv2.waitKey(0)
cv2.destroyAllWindows()