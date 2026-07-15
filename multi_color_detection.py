import cv2
import numpy as np

camera = cv2.VideoCapture(0)

colors = {
    "Red": ([0,70,50],[10,255,255],(0,0,255)),
    "Green": ([40,70,70],[80,255,255],(0,255,0)),
    "Blue": ([100,150,0],[140,255,255],(255,0,0)),
    "Yellow": ([20,100,100],[35,255,255],(0,255,255))
}

while True:

    ret, frame = camera.read()

    if not ret:
        break

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    for color_name, (lower, upper, box_color) in colors.items():

        lower = np.array(lower)
        upper = np.array(upper)

        mask = cv2.inRange(hsv, lower, upper)

        contours, _ = cv2.findContours(mask,
                                       cv2.RETR_EXTERNAL,
                                       cv2.CHAIN_APPROX_SIMPLE)

        for contour in contours:

            if cv2.contourArea(contour) > 500:

                x,y,w,h = cv2.boundingRect(contour)

                cv2.rectangle(frame,(x,y),(x+w,y+h),box_color,2)

                cv2.putText(frame,
                            color_name,
                            (x,y-10),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.7,
                            box_color,
                            2)

    cv2.imshow("Multi Color Detection",frame)

    if cv2.waitKey(1) & 0xFF==ord('q'):
        break

camera.release()
cv2.destroyAllWindows()