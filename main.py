import sys
import cv2

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton
)

from PyQt6.QtGui import (
    QImage,
    QPixmap
)

from PyQt6.QtCore import (
    QTimer
)


class MainWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("DOBOT Robotic Arm Control System")
        self.resize(900, 650)

        # -------------------------
        # Current Mode
        # -------------------------
        self.mode = "camera"

        # -------------------------
        # QR Detector
        # -------------------------
        self.qr_detector = cv2.QRCodeDetector()

        # -------------------------
        # ArUco Detector
        # -------------------------
        self.aruco_dict = cv2.aruco.getPredefinedDictionary(
            cv2.aruco.DICT_4X4_50
        )

        self.aruco_params = cv2.aruco.DetectorParameters()

        self.aruco_detector = cv2.aruco.ArucoDetector(
            self.aruco_dict,
            self.aruco_params
        )

        # -------------------------
        # Face Detector
        # -------------------------
        self.face_cascade = cv2.CascadeClassifier(
            "haarcascade_frontalface_default.xml"
        )

        # -------------------------
        # Window Title
        # -------------------------
        self.title = QLabel(
            "DOBOT Robotic Arm Control System",
            self
        )

        self.title.setGeometry(
            200,
            10,
            600,
            35
        )

        self.title.setStyleSheet(
            "font-size:22px;font-weight:bold;"
        )

        # -------------------------
        # Camera Area
        # -------------------------
        self.camera_label = QLabel(self)

        self.camera_label.setGeometry(
            150,
            60,
            600,
            400
        )

        self.camera_label.setStyleSheet(
            "border:2px solid black;"
            "background-color:lightgray;"
        )

        self.camera_label.setText("Camera Feed")

        # -------------------------
        # Start Button
        # -------------------------
        self.start_button = QPushButton(
            "Start Camera",
            self
        )

        self.start_button.setGeometry(
            40,
            500,
            140,
            40
        )

        self.start_button.clicked.connect(
            self.start_camera
        )

        # -------------------------
        # Stop Button
        # -------------------------
        self.stop_button = QPushButton(
            "Stop Camera",
            self
        )

        self.stop_button.setGeometry(
            200,
            500,
            140,
            40
        )

        self.stop_button.clicked.connect(
            self.stop_camera
        )

        # -------------------------
        # QR Button
        # -------------------------
        self.qr_button = QPushButton(
            "QR Detection",
            self
        )

        self.qr_button.setGeometry(
            360,
            500,
            140,
            40
        )

        self.qr_button.clicked.connect(
            self.enable_qr
        )

        # -------------------------
        # ArUco Button
        # -------------------------
        self.aruco_button = QPushButton(
            "ArUco Detection",
            self
        )

        self.aruco_button.setGeometry(
            520,
            500,
            150,
            40
        )

        self.aruco_button.clicked.connect(
            self.enable_aruco
        )

        # -------------------------
        # Face Button
        # -------------------------
        self.face_button = QPushButton(
            "Face Detection",
            self
        )

        self.face_button.setGeometry(
            690,
            500,
            150,
            40
        )

        self.face_button.clicked.connect(
            self.enable_face
        )

        # -------------------------
        # Status Label
        # -------------------------
        self.status = QLabel(
            "Status : Camera Stopped",
            self
        )

        self.status.setGeometry(
            250,
            570,
            450,
            30
        )

        self.status.setStyleSheet(
            "font-size:16px;font-weight:bold;"
        )

        # -------------------------
        # Camera
        # -------------------------
        self.camera = cv2.VideoCapture(0)

        # -------------------------
        # Timer
        # -------------------------
        self.timer = QTimer()

        self.timer.timeout.connect(
            self.update_frame
        )

    # =================================

    def start_camera(self):

        self.mode = "camera"

        self.timer.start(30)

        self.status.setText(
            "Status : Camera Started"
        )

    # =================================

    def stop_camera(self):

        self.timer.stop()

        self.camera_label.clear()

        self.camera_label.setText(
            "Camera Feed"
        )

        self.status.setText(
            "Status : Camera Stopped"
        )

    # =================================

    def enable_qr(self):

        self.mode = "qr"

        self.status.setText(
            "Status : QR Detection Enabled"
        )

    # =================================

    def enable_aruco(self):

        self.mode = "aruco"

        self.status.setText(
            "Status : ArUco Detection Enabled"
        )

    # =================================

    def enable_face(self):

        self.mode = "face"

        self.status.setText(
            "Status : Face Detection Enabled"
        )

    # =================================

    def update_frame(self):

        ret, frame = self.camera.read()

        if not ret:
            return
    # -------------------------
    # QR Detection
    # -------------------------
        if self.mode == "qr":

            data, points, _ = self.qr_detector.detectAndDecode(frame)

            if points is not None and data != "":

                points = points.astype(int)

                for i in range(4):

                    pt1 = tuple(points[0][i])
                    pt2 = tuple(points[0][(i + 1) % 4])

                    cv2.line(frame, pt1, pt2, (0, 255, 0), 3)

                cv2.putText(
                    frame,
                    data,
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (255, 0, 0),
                    2
                )

                self.status.setText(
                    f"QR Detected : {data}"
                )

    # -------------------------
    # ArUco Detection
    # -------------------------
        elif self.mode == "aruco":

            corners, ids, _ = self.aruco_detector.detectMarkers(frame)

            if ids is not None:

                cv2.aruco.drawDetectedMarkers(
                    frame,
                    corners,
                    ids
                )

                for i in range(len(ids)):

                    marker_id = int(ids[i][0])

                    x = int(corners[i][0][0][0])
                    y = int(corners[i][0][0][1])

                    cv2.putText(
                        frame,
                        f"ID : {marker_id}",
                        (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.8,
                        (0, 255, 0),
                        2
                    )

                    self.status.setText(
                        f"ArUco Marker : {marker_id}"
                    )

    # -------------------------
    # Face Detection
    # -------------------------
        elif self.mode == "face":

            gray = cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2GRAY
            )

            faces = self.face_cascade.detectMultiScale(
                gray,
                1.3,
                5
            )

            for (x, y, w, h) in faces:

                cv2.rectangle(
                    frame,
                    (x, y),
                    (x + w, y + h),
                    (255, 0, 0),
                    2
                )

                self.status.setText(
                    "Face Detected"
                )

    # -------------------------
    # Show Camera
    # -------------------------

        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        h, w, ch = rgb.shape

        image = QImage(
            rgb.data,
            w,
            h,
            ch * w,
            QImage.Format.Format_RGB888
        )

        pixmap = QPixmap.fromImage(image)

        self.camera_label.setPixmap(
            pixmap.scaled(
                self.camera_label.width(),
                self.camera_label.height()
            )
        )

    # =================================

    def closeEvent(self, event):

        self.camera.release()

        event.accept()


app = QApplication(sys.argv)

window = MainWindow()

window.show()

sys.exit(app.exec())