from PySide6.QtGui import QTextCursor, QTextCharFormat, QBrush, QColor
from PySide6.QtWidgets import QTextEdit
from PySide6.QtCore import Qt

from local_model import generate_question, generate_feedback

# note: this class imported my `questions_dialog.py` file...

class chat_text_window(QTextEdit):
    def __init__(self):
        super().__init__()

        self.setReadOnly(True)
        # `self` = `qtextedit`

        self.section_title = ""
        self.current_question = ""

        self.insert_text("start by selecting a 'section' to pick a topic, a question will be generated, ", True)
        self.insert_text("you may type a responce via 'responce' and then press 'enter' on your keyboard...\n", True)
        self.insert_text("once the model has marked your answer, 'next question' clears the page and gives you a fresh question...\n", True)
        self.insert_text("\n")


    def keyPressEvent(self, users_keypress):
    # activated on `keypress` in `qtextedit`

        key_pressed = users_keypress.key()

        if key_pressed == Qt.Key_Return:

            self.send_answer()
            return

        if key_pressed == Qt.Key_Backspace:

            window_text = self.toPlainText()
            # converts `qtextwidget` content

            if window_text[-10:] == "responce: ":
            # ensures `responce` can't be deleted
                return

        super().keyPressEvent(users_keypress)
        # other key presses act as normal now


    def new_section_chosen(self, new_selected_section):
        # argument `self` = `qtextedit` instance
        self.clear()

        self.current_question = ""

        self.section_title = new_selected_section
        # new selected topic updated within class

        self.insert_next_question()


    def insert_next_question(self):

        self.insert_text("generating question... the local model may take a few moments to respond...\n\n", False)

        generated_result = generate_question(self.section_title)

        text_question = generated_result[0]
        # two value are returned via method
        topic_title = generated_result[1]

        self.current_question = text_question
        self.current_topic_title = topic_title

        self.clear()

        self.insert_text("start by selecting a 'section' to pick a topic, a question will be generated, ")
        self.insert_text("you may type a responce via 'responce' and then press 'enter' on your keyboard...\n")
        self.insert_text("once the model has marked your answer, 'next question' clears the page and gives you a fresh question...\n")
        self.insert_text("\n")

        self.insert_text(text_question, True)
        self.insert_text("\n\n")
        self.insert_text("responce: ")

        self.setReadOnly(False)
        return


    def send_answer(self):

        qtextedit_text = self.toPlainText()

        last_line = qtextedit_text.split("\n").pop()

        user_answer = last_line[10:]
        # seperates `responce:` part

        if user_answer == "":
            return

        local_model_response = generate_feedback(
            self.section_title, self.current_topic_title, self.current_question, user_answer)

        self.insert_text("\n\n")

        self.insert_text(local_model_response, True)
        # responce added, under users initial answer

        self.insert_text("\n\n")

        self.insert_text("click 'next question' to move on...\n")

        self.setReadOnly(True)
        # locks `qtextedit`...


    def insert_text(self, text, highlight_text = False):

        text_cursor = self.textCursor()
        # can access the text cursor...
        text_cursor.movePosition(QTextCursor.End)

        message_format = QTextCharFormat()

        if highlight_text == True:

            colour = QColor(240, 240, 240)
            brush = QBrush(colour)
            message_format.setBackground(brush)

        text_cursor.insertText(text, message_format)
        # `cursor` class method, inserts at position

        self.moveCursor(QTextCursor.End)
        return
