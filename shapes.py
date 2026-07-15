import cv2

camera = cv2.VideoCapture(0)

while True:
    ret, frame = camera.read()

    if not ret:
        break

    # Draw Rectangle
    cv2.rectangle(frame, (50, 50), (250, 200), (0, 255, 0), 3)

    # Draw Circle
    cv2.circle(frame, (400, 150), 60, (255, 0, 0), 3)

    # Draw Line
    cv2.line(frame, (0, 0), (640, 480), (0, 0, 255), 2)

    # Display Text
    cv2.putText(frame, "DOBOT Project", (150, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1,
                (255, 255, 0), 2)

    cv2.imshow("Shapes Demo", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()