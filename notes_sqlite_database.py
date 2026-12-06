from sqlite3 import connect

def my_make_table():

    connection = connect("comptia_notes.db")
    cursor_object = connection.cursor()

    cursor_object.execute(
        "CREATE TABLE IF NOT EXISTS notes ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT,"
        "title TEXT NOT NULL DEFAULT '',"
        "note TEXT NOT NULL DEFAULT '')"
        )

    connection.commit()
    connection.close()
    return


def my_gather_notes():

    connection = connect("comptia_notes.db")
    cursor_object = connection.cursor()

    cursor_object.execute("SELECT id, title, note FROM notes")

    returned_list_object = []
    
    for row in cursor_object:

        note_dict_object = {"id": row[0], "title": row[1], "note": row[2]}
        returned_list_object.append(note_dict_object)

    connection.close()
    return returned_list_object


def my_new_note():

    connection = connect("comptia_notes.db")
    cursor_object = connection.cursor()

    cursor_object.execute("INSERT INTO notes (title, note) VALUES (?, ?)", ("untitled", ""))

    # this query is committed before the second connection is opened within the method below
    connection.commit()

    new_id = my_get_lastest_id()

    connection.close()
    return new_id


def my_get_lastest_id():

    connection = connect("comptia_notes.db")
    cursor_object = connection.cursor()

    cursor_object.execute("SELECT id FROM notes ORDER BY id")

    database_last_id = None

    for current_row in cursor_object:
        database_last_id = current_row[0]
    # `id` overwritten until its the last

    connection.close()
    return database_last_id


def my_save_existing_note(note_id, title, note):

    connection = connect("comptia_notes.db")
    cursor_object = connection.cursor()

    cursor_object.execute("UPDATE notes SET title = ?, note = ? WHERE id = ?", (title, note, note_id))

    connection.commit()
    connection.close()
    return


def my_delete_current_note(note_id):
    connection = connect("comptia_notes.db")
    cursor_object = connection.cursor()

    cursor_object.execute("DELETE FROM notes WHERE id = ?", (note_id,))

    connection.commit()
    connection.close()
    return

