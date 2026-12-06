from PySide6.QtWidgets import QDialog, QVBoxLayout, QListWidget, QHBoxLayout, QListWidget, QListWidgetItem, QTextEdit, QPushButton, QMessageBox
from notes_sqlite_database import my_gather_notes, my_new_note, my_save_existing_note, my_delete_current_note
from PySide6.QtCore import Qt

# global_current_note_id = None

class notes_widget(QDialog):
    def __init__(self):
        super().__init__()

        self.setWindowTitle(" notes")
        self.setMinimumSize(900, 650)

        self.current_displyed_note_id = None

        major_layout = QVBoxLayout(self)
        text_edit_row = QHBoxLayout()

        undo_button = QPushButton("undo")
        text_edit_row.addWidget(undo_button)

        redo_button = QPushButton("redo")
        text_edit_row.addWidget(redo_button)

        cut_button = QPushButton("cut")
        text_edit_row.addWidget(cut_button)

        copy_button = QPushButton("copy")
        text_edit_row.addWidget(copy_button)

        paste_button = QPushButton("paste")
        text_edit_row.addWidget(paste_button)

        select_all_button = QPushButton("select all")
        text_edit_row.addWidget(select_all_button)

        major_layout.addLayout(text_edit_row)

        center_window = QHBoxLayout()

        self.active_note_list = QListWidget()
        self.active_note_list.itemClicked.connect(self.note_selected)
        center_window.addWidget(self.active_note_list, 1)

        self.qtextedit_window = QTextEdit()
        self.qtextedit_window.setPlaceholderText("the first line of this note will act as the title, everything underneath is notes...")
        center_window.addWidget(self.qtextedit_window, 3)

        undo_button.clicked.connect(self.qtextedit_window.undo)
        redo_button.clicked.connect(self.qtextedit_window.redo)
        cut_button.clicked.connect(self.qtextedit_window.cut)
        copy_button.clicked.connect(self.qtextedit_window.copy)
        paste_button.clicked.connect(self.qtextedit_window.paste)
        select_all_button.clicked.connect(self.qtextedit_window.selectAll)

        major_layout.addLayout(center_window)

        bottom_button_menu = QHBoxLayout()

        new_button = QPushButton("new note")
        new_button.clicked.connect(self.start_new_note)
        bottom_button_menu.addWidget(new_button)

        self.refresh_button = QPushButton("refresh list")
        self.refresh_button.clicked.connect(self.refresh_note_list)
        bottom_button_menu.addWidget(self.refresh_button)

        delete_button = QPushButton("delete")
        delete_button.clicked.connect(self.delete_current_note)
        bottom_button_menu.addWidget(delete_button)

        major_layout.addLayout(bottom_button_menu)

        self.refresh_note_list()

        all_notes_variable = my_gather_notes()
        # list of dicts, with items holding...
        # int `id`, str `title`, `note` values

        if len(all_notes_variable) != 0:
            first_item_id = all_notes_variable[0]["id"]
            self.open_note_with_id(first_item_id)


    def refresh_note_list(self):

        self.active_note_list.clear()
        # `qlistwidget` object method

        list_of_dicts = my_gather_notes()

        for note_dict in list_of_dicts:

            current_title = note_dict["title"]
            list_item = QListWidgetItem(current_title)

            list_item.setData(Qt.UserRole, note_dict["id"])
            # `id` stored for later sqlite database contact

            self.active_note_list.addItem(list_item)


    def open_note_with_id(self, passed_note_id):

        list_of_dicts = my_gather_notes()

        for note_dict in list_of_dicts:

            if note_dict["id"] == passed_note_id:

                self.current_displyed_note_id = passed_note_id

                text_to_be_displayed = note_dict["title"]
                # first line is used as the note title...

                text_to_be_displayed += "\n"
                text_to_be_displayed += note_dict["note"]

                self.qtextedit_window.setPlainText(text_to_be_displayed)

        self.refresh_note_list()


    def note_selected(self, selected_list_item):
    # list item selected passed by `itemClicked`

        self.save_current_note_open()

        selected_note_id = selected_list_item.data(Qt.UserRole)

        self.open_note_with_id(selected_note_id)


    def save_current_note_open(self):
        # saves `qtextedit`s contents

        text_to_save = self.qtextedit_window.toPlainText()

        if text_to_save == "":
            # exit
            return

        all_lines = text_to_save.split("\n")

        title_text = all_lines[0].strip()

        text_without_title = ""

        for line in all_lines[1:]:

            text_without_title += line + "\n"

        if self.current_displyed_note_id == None:
            self.current_displyed_note_id = my_new_note()

        my_save_existing_note(self.current_displyed_note_id, title_text, text_without_title)


    def start_new_note(self):
        self.save_current_note_open()

        self.qtextedit_window.clear()

        self.current_displyed_note_id = None
        # a note with `None` as its given...
        # id, is auto incremented one stored

        self.refresh_note_list()


    def delete_current_note(self):

        if self.current_displyed_note_id == None:
            return

        confirmation = QMessageBox.question(self, "confirmation", "are you sure you want to delete this note?", QMessageBox.Yes | QMessageBox.No)

        if confirmation == QMessageBox.No:
            return

        my_delete_current_note(self.current_displyed_note_id)

        self.current_displyed_note_id = None

        self.qtextedit_window.clear()

        self.refresh_note_list()