from PySide6.QtWidgets import QPushButton, QDialog, QLabel, QVBoxLayout
from PySide6.QtCore import Qt

from acronym_dialog import acronym_dialog
from notes_dialog import notes_widget
from questions_dialog import questions_dialog

class select_page_dialog(QDialog):
    def __init__(self):
        super().__init__()

        self.setWindowTitle(" a+ comptia practice tool")
        self.setFixedSize(475, 375)

        major_layout = QVBoxLayout(self)
        major_layout.setAlignment(Qt.AlignCenter)

        options_label = QLabel("choose a page...")
        options_label.setAlignment(Qt.AlignCenter)
        major_layout.addWidget(options_label)

        major_layout.addSpacing(15)

        acronyms = QPushButton("acronyms")
        acronyms.setFixedSize(225, 35)
        acronyms.clicked.connect(self.choose_acronyms)
        major_layout.addWidget(acronyms)

        notes = QPushButton("notes")
        notes.setFixedSize(225, 35)
        notes.clicked.connect(self.choose_notes)
        major_layout.addWidget(notes)

        ai_questions = QPushButton("ai questions")
        ai_questions.setFixedSize(225, 35)
        ai_questions.clicked.connect(self.choose_ai_questions)
        major_layout.addWidget(ai_questions)

        help_button = QPushButton("help")
        help_button.setFixedSize(225, 35)
        help_button.clicked.connect(self.show_help)
        major_layout.addWidget(help_button)


    def choose_acronyms(self):
        acronym_dialog().exec()


    def choose_notes(self):
        notes_widget().exec()


    def choose_ai_questions(self):
        questions_dialog().exec()


    def show_help(self):
        help_dialog = QDialog(self)
        help_dialog.setWindowTitle("help")
        help_dialog.setFixedSize(400, 175)

        minor_layout = QVBoxLayout(help_dialog)

        acronyms_help = QLabel("acronyms option:\nidentify the acronyms given to you as a series of questions.")
        minor_layout.addWidget(acronyms_help)

        notes_help = QLabel("notes option:\nwrite and record your notes, on the side when studying.")
        minor_layout.addWidget(notes_help)

        ai_help = QLabel("ai questions option:\nselect a topic title and generate revision questions using local ai.")
        minor_layout.addWidget(ai_help)

        help_dialog.exec()

