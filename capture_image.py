import cv2

camera = cv2.VideoCapture(0)

while True:
    ret, frame = camera.read()

    if not ret:
        break

    cv2.imshow("Press S to Save Image", frame)

    key = cv2.waitKey(1)

    # Press S to save the image
    if key == ord('s'):
        cv2.imwrite("captured_image.jpg", frame)
        print("Image Saved Successfully!")

    # Press Q to quit
    elif key == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()