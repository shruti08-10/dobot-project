import cv2

# Open webcam
camera = cv2.VideoCapture(0)

# Check camera
if not camera.isOpened():
    print("Error: Could not open camera.")
    exit()

# Set camera resolution
camera.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

# Load ArUco dictionary
aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)

# Create detector parameters
parameters = cv2.aruco.DetectorParameters()

# Create detector
detector = cv2.aruco.ArucoDetector(aruco_dict, parameters)

while True:

    ret, frame = camera.read()

    if not ret:
        break

    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detect ArUco markers
    corners, ids, rejected = detector.detectMarkers(gray)

    if ids is not None:

        # Draw green boundary around marker
        cv2.aruco.drawDetectedMarkers(frame, corners, ids)

        # Display Marker ID
        for i in range(len(ids)):

            marker_id = int(ids[i][0])

            x = int(corners[i][0][0][0])
            y = int(corners[i][0][0][1])

            cv2.putText(
                frame,
                f"Marker ID: {marker_id}",
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

            print("Marker Detected:", marker_id)

    else:

        cv2.putText(
            frame,
            "No Marker Found",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            2
        )

    cv2.imshow("ArUco Detection", frame)

    # Press Q to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()