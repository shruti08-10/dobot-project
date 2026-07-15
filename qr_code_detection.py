import cv2

# Open webcam
camera = cv2.VideoCapture(0)

# Create QR Code detector
detector = cv2.QRCodeDetector()

while True:

    ret, frame = camera.read()

    if not ret:
        break

    # Detect and decode QR code
    data, points, _ = detector.detectAndDecode(frame)

    if points is not None and data != "":

        points = points.astype(int)

        # Draw green box
        for i in range(4):
            pt1 = tuple(points[0][i])
            pt2 = tuple(points[0][(i + 1) % 4])
            cv2.line(frame, pt1, pt2, (0, 255, 0), 3)

        # Display decoded text
        cv2.putText(
            frame,
            data,
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255, 0, 0),
            2
        )

        print("QR Code:", data)

    cv2.imshow("QR Code Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()