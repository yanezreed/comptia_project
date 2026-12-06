from PySide6.QtWidgets import QApplication, QMessageBox
import sqlite3
import ollama
import sys

from notes_sqlite_database import my_make_table
from start_app_dialog import start_app_dialog

from qt_style_sheet import qss_style_sheet


def main():

    app = QApplication()

    # passes the qss string to qt tree
    app.setStyleSheet(qss_style_sheet)


    ollama_working = check_ollama()
    database_found = check_for_database_file()

    returned_status_string = check_qdialog_data(ollama_working, database_found)

    status_box = QMessageBox()
    status_box.setWindowTitle("initial start up check")
    status_box.setText(returned_status_string)
    status_box.exec()

    if ollama_working == False:
        sys.exit()

    # creates table
    # if not exists
    my_make_table()

    start_app_dialog().exec()
    sys.exit()

def check_ollama():

    ollama_api_status = False

    test_message = {"role": "user", "content": "hello"}

    test_message = [test_message]
    # list formatting is required

    try:
        local_model_response = ollama.chat(
            model = "llama3.1:8b", 
            messages = test_message
        )

        actual_reply_text = local_model_response["message"]["content"]

        if actual_reply_text != "":
            ollama_api_status = True

    except:
        pass

    return ollama_api_status


def check_for_database_file():

    database_found = False

    try:
        connection = sqlite3.connect("comptia_notes.db")
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM notes")
        # if the `notes` table can't be found
        # then the `except` will be triggered

        connection.close()
        database_found = True

    except:
        pass

    return database_found


def check_qdialog_data(ollama_working, database_found):

    qdialog_text = ""

    if ollama_working == True:
        qdialog_text += "model status:\nollama api is running, and the local illama model has responded\n\n"
    else:
        qdialog_text += "model status:\ncould not be contacted, please make sure ollama is running and the llama3.8b model has been loaded\n\n"


    if database_found == True:
        qdialog_text += "database status:\nyour comptia notes have been loaded"
    else:
        qdialog_text += "database status:\nthe file `comptia_notes` could not be read, this may be your first time using this application"

    return qdialog_text

if __name__ == "__main__":
    main()