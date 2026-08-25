#!/usr/bin/env python3
#REQ: pip install pyqt6 qrcode pillow
#RUN: python qr_code_generator.py
import os
import sys

from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout, QLineEdit, QLabel
from PyQt6.QtGui import QPixmap, QIcon
from PyQt6.QtCore import Qt
import qrcode
import re


def validate_link(link):
    pattern = r"^https?:\/\/[a-zA-Z0-9\-\.]+\.(com|org|net|int|edu|gov|mil|arpa|us|uk|ca|au|de|fr|jp|br|in|za|ru|cn|mx|it|es)*"
    return bool(re.match(pattern, link))


class Window(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("QR Code Generator")
        self.setWindowIcon(QIcon("resources/logo.png"))
        self.setToolTip("Generate QR Code")
        self.setGeometry(100, 100, 400, 300)

        layout = QVBoxLayout()
        self.setLayout(layout)

        self.link_input = QLineEdit()
        self.link_input.setPlaceholderText("Enter hyperlink starting with https:// or http://")
        layout.addWidget(self.link_input)

        button = QPushButton("Generate QR Code")
        button.clicked.connect(self.generate_qr_code)
        layout.addWidget(button)

        self.qr_code_label = QLabel()
        layout.addWidget(self.qr_code_label)

    def generate_qr_code(self):
        link = self.link_input.text()

        # Validate the input link
        if not validate_link(link):
            self.qr_code_label.setText("Invalid hyperlink. Please ensure it starts with https:// and ending with a valid domain.")
            return

        qr = qrcode.QRCode(
            version=1,
            box_size=10,
            border=5)
        qr.add_data(link)
        qr.make(fit=True)
        try:
            img = qr.make_image(fill_color="black", back_color="white")
            img.save("resources/qrcode.png")

            pixmap = QPixmap("resources/qrcode.png")
            self.qr_code_label.setPixmap(pixmap.scaled(400, 400,Qt.AspectRatioMode.KeepAspectRatio,Qt.TransformationMode.SmoothTransformation))
            self.qr_code_label.setAlignment(Qt.AlignmentFlag.AlignVCenter)
            self.qr_code_label.setAlignment(Qt.AlignmentFlag.AlignHCenter)

            os.remove("resources/qrcode.png")
        except Exception as e:
            print("how do you get this error? "+str(e))



if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Window()
    window.show()
    sys.exit(app.exec())