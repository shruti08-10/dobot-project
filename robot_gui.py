import sys
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout
)
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt

app = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle("DOBOT Robotic Arm")
window.resize(800, 600)

# Main Layout
layout = QVBoxLayout()

# Title
title = QLabel("DOBOT ROBOTIC ARM CONTROL SYSTEM")
title.setFont(QFont("Arial", 18))
title.setAlignment(Qt.AlignmentFlag.AlignCenter)

# Buttons
start_button = QPushButton("Start Camera")
stop_button = QPushButton("Stop Camera")
exit_button = QPushButton("Exit")

# Exit Button Function
exit_button.clicked.connect(window.close)

# Add Widgets
layout.addWidget(title)
layout.addWidget(start_button)
layout.addWidget(stop_button)
layout.addWidget(exit_button)

window.setLayout(layout)

window.show()

sys.exit(app.exec())