from PySide6.QtWidgets import QDialog, QPushButton, QVBoxLayout, QComboBox, QHBoxLayout, QLabel

from chat_window import chat_text_window
from section_data import section_data

class questions_dialog(QDialog):
    def __init__(self):
        super().__init__()

        self.setWindowTitle(" question generation")
        self.setMinimumSize(900, 650)

        major_layout = QVBoxLayout(self)

        self.qtextedit_window = chat_text_window()
        # now have access to `chat_window` methods
        major_layout.addWidget(self.qtextedit_window)

        bottom_button_row = QHBoxLayout()

        self.selection_button = QPushButton("select section")
        self.selection_button.clicked.connect(self.pick_section_topic)
        bottom_button_row.addWidget(self.selection_button)

        self.reset_button = QPushButton("")
        self.reset_button.clicked.connect(self.temp_slot)
        bottom_button_row.addWidget(self.reset_button)

        self.next_question_button = QPushButton("next question")
        self.next_question_button.clicked.connect(self.qtextedit_window.insert_next_question)
        # note: the instance method returns nothing, its side effect -> new question added...
        bottom_button_row.addWidget(self.next_question_button)

        major_layout.addLayout(bottom_button_row)

        self.next_question_button.setEnabled(False)
        # note: button enabled only after selection


    def pick_section_topic(self):

        section_selection_dialog = section_dialog(self)
        # create new instance of `section_dialog` below

        if section_selection_dialog.exec() == True:
            # `true` signifies an `accepted` dialog

            section_title = section_selection_dialog.dropdown_box.currentText()

            self.qtextedit_window.new_section_chosen(section_title)
            # whatevr section chosen -> the process restarts

            self.next_question_button.setEnabled(True)

        elif section_selection_dialog.exec() == False:
            return


    def temp_slot(self):
        return

    
class section_dialog(QDialog):
# called when a section chosen
    def __init__(self, parent):
        super().__init__(parent)

        self.setWindowTitle("select section")
        self.setMinimumWidth(350)

        major_layout = QVBoxLayout(self)

        qlabel = QLabel("pick the section you want to revise, then press 'ok'\n")
        major_layout.addWidget(qlabel)

        self.dropdown_box = QComboBox()

        section_titles = list(section_data.keys())
        # section datas keys are returned (titles)

        for section_title in section_titles:
            self.dropdown_box.addItem(section_title)
            # no need to convert keys (already strs)

        major_layout.addWidget(self.dropdown_box)

        okay_button = QPushButton("okay")
        okay_button.clicked.connect(self.accept)
        major_layout.addWidget(okay_button)