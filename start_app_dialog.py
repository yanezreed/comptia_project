from PySide6.QtWidgets import QDialog, QVBoxLayout, QLabel, QPushButton
from PySide6.QtCore import Qt

from select_page_dialog import select_page_dialog

class start_app_dialog(QDialog):
    def __init__(self):
        super().__init__()

        self.setWindowTitle(" a+ comptia practice tool")
        self.setFixedSize(475, 375)

        major_layout = QVBoxLayout(self)
        major_layout.setAlignment(Qt.AlignCenter)

        placeholder = QLabel("comptia practice")
        placeholder.setAlignment(Qt.AlignCenter)
        placeholder.setStyleSheet("font-size: 25px")
        major_layout.addWidget(placeholder)

        major_layout.addSpacing(15)

        start = QPushButton("start")
        start.setFixedSize(225, 35)
        start.clicked.connect(self.start_pressed)

        major_layout.addWidget(start)

    def start_pressed(self):
        self.hide()
        select_page_dialog().exec()
        self.accept()