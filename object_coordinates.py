import cv2
import numpy as np

camera = cv2.VideoCapture(0)

while True:

    ret, frame = camera.read()

    if not ret:
        break

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    lower_red = np.array([0,70,50])
    upper_red = np.array([10,255,255])

    mask = cv2.inRange(hsv, lower_red, upper_red)

    contours, _ = cv2.findContours(mask,
                                   cv2.RETR_EXTERNAL,
                                   cv2.CHAIN_APPROX_SIMPLE)

    for contour in contours:

        if cv2.contourArea(contour) > 500:

            x, y, w, h = cv2.boundingRect(contour)

            # Center coordinates
            cx = x + w // 2
            cy = y + h // 2

            cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)

            cv2.circle(frame,(cx,cy),5,(255,0,0),-1)

            cv2.putText(frame,
                        f"X:{cx} Y:{cy}",
                        (x,y-10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6,
                        (0,255,0),
                        2)

            print("Object Center:",cx,cy)

    cv2.imshow("Coordinates",frame)

    if cv2.waitKey(1)&0xFF==ord('q'):
        break

camera.release()
cv2.destroyAllWindows()