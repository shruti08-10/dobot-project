import sys
from PyQt6.QtWidgets import QApplication, QWidget

# Create the application
app = QApplication(sys.argv)

# Create a window
window = QWidget()

# Set window title
window.setWindowTitle("DOBOT Robotic Arm")

# Set window size
window.resize(800, 600)

# Show the window
window.show()

# Run the application
sys.exit(app.exec())