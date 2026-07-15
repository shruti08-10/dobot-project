import sys
import cv2

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout
)

from PyQt6.QtGui import QImage, QPixmap
from PyQt6.QtCore import QTimer, Qt


class CameraWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("DOBOT Camera")
        self.resize(900, 700)

        # Camera Label
        self.camera_label = QLabel()
        self.camera_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.camera_label.setFixedSize(800, 500)

        # Buttons
        self.start_button = QPushButton("Start Camera")
        self.stop_button = QPushButton("Stop Camera")

        # Layout
        layout = QVBoxLayout()

        layout.addWidget(self.camera_label)
        layout.addWidget(self.start_button)
        layout.addWidget(self.stop_button)

        self.setLayout(layout)

        # Camera
        self.camera = cv2.VideoCapture(0)

        # Timer
        self.timer = QTimer()

        self.start_button.clicked.connect(self.start_camera)
        self.stop_button.clicked.connect(self.stop_camera)

    def start_camera(self):
        self.timer.timeout.connect(self.update_frame)
        self.timer.start(30)

    def stop_camera(self):
        self.timer.stop()

    def update_frame(self):

        ret, frame = self.camera.read()

        if ret:

            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            h, w, ch = frame.shape

            image = QImage(
                frame.data,
                w,
                h,
                ch * w,
                QImage.Format.Format_RGB888
            )

            pixmap = QPixmap.fromImage(image)

            self.camera_label.setPixmap(pixmap)

    def closeEvent(self, event):
        self.camera.release()
        event.accept()


app = QApplication(sys.argv)

window = CameraWindow()

window.show()

sys.exit(app.exec())