from PySide6.QtWidgets import QVBoxLayout, QDialog, QHBoxLayout, QTextEdit, QPushButton
from PySide6.QtGui import QTextCursor, QTextCharFormat, QColor, QBrush
from PySide6.QtCore import Qt
import random # std py libary

from acronym_data import list_of_acronyms

class actual_text_window(QTextEdit):
    def keyPressEvent(self, user_keypress):
    # `self` is an instance of a `qtextedit`
    
        textbox_value = self
        key_pressed = user_keypress.key()

        if key_pressed == Qt.Key_Return:
        # checks answer on `enter` press
            textbox_value.parent().check_answer()
            return

        textbox_value.moveCursor(QTextCursor.End)
        # cursur moved on keypress to end of text

        textbox_value = textbox_value.toPlainText()
        # grabs user written text within the widget

        if key_pressed == Qt.Key_Backspace:
            if textbox_value[-8:] == "answer: ":
            # ensures `answer:` can't be removed
                return

        super().keyPressEvent(user_keypress)
        # all other keypresses set to default
        # as keypress as a signal was changed


class acronym_dialog(QDialog):
    def __init__(self):
        super().__init__()

        self.setWindowTitle(" acronym test")
        self.setMinimumSize(900, 650)

        major_layout = QVBoxLayout(self)

        self.actual_text_window = actual_text_window()
        # initialises instance of `actual_text_window`

        major_layout.addWidget(self.actual_text_window)

        button_row = QHBoxLayout()

        self.menu_button = QPushButton("reset")
        self.menu_button.clicked.connect(self.reset_text_window)
        button_row.addWidget(self.menu_button)

        self.reset_button = QPushButton("")
        self.reset_button.clicked.connect(self.temp_slot)
        button_row.addWidget(self.reset_button)

        self.skip_button = QPushButton("skip")
        self.skip_button.clicked.connect(self.skip_acronym)
        button_row.addWidget(self.skip_button)

        major_layout.addLayout(button_row)

        self.insert_text(" type the full meaning of the acronym after 'answer', then press the enter button on your keyboard to check the reply,\n"
                      " if stuck click 'skip' to reveal the answer and a short note, 'reset' also clears the screen for a fresh start.\n\n")

        self.insert_the_next_acronym()


    def insert_the_next_acronym(self):

        random_tuple = random.choice(list_of_acronyms)

        self.current_acronym = random_tuple[0]
        self.current_meaning = random_tuple[1]
        self.current_explanation = random_tuple[2]

        self.insert_text("acronym: " + self.current_acronym, highlight_text = True)

        self.insert_text("\n\nanswer: ")

        self.actual_text_window.setFocus()


    def temp_slot(self):
        return


    def check_answer(self):

        full_text = self.actual_text_window.toPlainText()
        # `plaintext` needed to convert contents to a str

        last_answer_line = full_text.split("\n").pop()
        # stack/pop is stack terminology from cs50x...
        # and is a python method to grab the last item

        users_answer = last_answer_line.split("answer: ").pop()

        users_answer = users_answer.lower()
        # removed `-` from written and correct answer 
        users_answer = users_answer.replace("-", " ")

        database_answer = self.current_meaning.lower()
        database_answer = database_answer.replace("-", " ")

        if users_answer == database_answer:
            self.insert_text(" \U0001F5F8")
            self.insert_text("\n\n")

            self.insert_the_next_acronym()


    def skip_acronym(self):

        cursor = self.actual_text_window.textCursor()
        cursor.movePosition(QTextCursor.End)

        text_selected = cursor

        text_selected.movePosition(QTextCursor.StartOfBlock, QTextCursor.KeepAnchor)
        # this line selects text from the start of the block (last line), to the end
        text_selected.insertText("")
        # last line text is replaced

        self.insert_text(f"answer: {self.current_meaning}")
        self.insert_text("\n")

        self.insert_text(f"note: {self.current_explanation}")
        self.insert_text("\n\n")

        self.insert_the_next_acronym()


    def insert_text(self, text, highlight_text = False):

        cursor = self.actual_text_window.textCursor()
        cursor.movePosition(QTextCursor.End)

        message_format = QTextCharFormat()
        # formatting object required to...

        if highlight_text == True:

            colour = QColor(240, 240, 240)
            brush = QBrush(colour)
            message_format.setBackground(brush)

        cursor.insertText(text, message_format)
        # text and formatting applied at cursor


    def reset_text_window(self):

        self.actual_text_window.clear()

        self.insert_text(" type your reply after 'answer' then press 'enter' on your keyboard,")
        self.insert_text(" 'skip' will reveal the answer plus a short note...\n\n")

        self.insert_the_next_acronym()
