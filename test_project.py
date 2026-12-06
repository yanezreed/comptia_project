from project import check_ollama, check_for_database_file, check_qdialog_data

def test_check_ollama():

    ollama_result = check_ollama()

    if ollama_result == True or ollama_result == False:
        # ensures expected results are produced only...
        expected_output = True

    else:
        expected_output = False

    assert expected_output == True


    dialog_text = check_qdialog_data(ollama_result, database_found = True)
    # expected result for `check_qdialog_data` if `check_ollama` is either
    # `true` or `false`, noting the database in both cases is always found

    if ollama_result == True:
        expected_text = "model status:\nollama api is running, and the local illama model has responded\n\n" "database status:\nyour comptia notes have been loaded"

    elif ollama_result == False:
        expected_text = "model status:\ncould not be contacted, please make sure ollama is running and the llama3.8b model has been loaded\n\n" "database status:\nyour comptia notes have been loaded"

    assert dialog_text == expected_text


def test_check_for_database_file():

    database_result = check_for_database_file()

    if database_result == True or database_result == False:
        expected_output = True

    else:
        expected_output = False

    assert expected_output == True


    # the third method `check_qdialog_data` is checked with both possible results produced...
    dialog_text = check_qdialog_data(ollama_working = True, database_found = database_result)

    if database_result == True:
        expected_text = "model status:\nollama api is running, and the local illama model has responded\n\n" "database status:\nyour comptia notes have been loaded"

    else:
        expected_text = "model status:\nollama api is running, and the local illama model has responded\n\n" "database status:\nthe file `comptia_notes` could not be read, this may be your first time using this application"

    assert dialog_text == expected_text


def test_check_qdialog_data():
    # all possible outcomes...

    dialog_text = check_qdialog_data(ollama_working = True, database_found = True)
    assert dialog_text == "model status:\nollama api is running, and the local illama model has responded\n\n" "database status:\nyour comptia notes have been loaded"


    dialog_text = check_qdialog_data(ollama_working = True, database_found = False)
    assert dialog_text == "model status:\nollama api is running, and the local illama model has responded\n\n" "database status:\nthe file `comptia_notes` could not be read, this may be your first time using this application"


    dialog_text = check_qdialog_data(ollama_working = False, database_found = True)
    assert dialog_text == "model status:\ncould not be contacted, please make sure ollama is running and the llama3.8b model has been loaded\n\n" "database status:\nyour comptia notes have been loaded"


    dialog_text = check_qdialog_data(ollama_working = False, database_found = False)
    assert dialog_text == "model status:\ncould not be contacted, please make sure ollama is running and the llama3.8b model has been loaded\n\n" "database status:\nthe file `comptia_notes` could not be read, this may be your first time using this application"