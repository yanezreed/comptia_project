# Comptia Core One Revision App

#### Video Demo: https://youtu.be/mJmNBXlyn0k

#### Description: This project consists of a desktop application, developed as a personal revision tool to assist possible users in preparing to pass the comptia a+ core one exam.

## Overview

Primarily the aim of this application is to test the user’s existing knowledge. Done so through the quizzing of users on specific acronyms meanings that are required to be memorised, as well as asking them to answer generated questions covering various topics within the course. It also includes a notes section, meant to offer users a way to jot down and expand on topics they find particularly difficult.

To achieve this, the application has been built with access to a locally installed ai model, alongside a collection of course information stored within the files in the project directory. This information is utilized to construct the prompts required to generate relevant and realistic exam questions based on the comptia core one syllabus.

Lastly, this application also includes an integrated sqlite database, to allow users to store their notes inputted within the ui. Ensuring that topics that the user is repeatedly struggling with can be documented and revisited at a later date.

## Project files

`project.py` - holds the three startup checks, as well as the original main code…

`test_project.py` - includes one pytest for each of the functions in the file above…

`requirements.txt` - ensure pyside6 and ollama are installed…

`start_app_dialog` and `select_page_dialog.py` - runs the initial start screen as well as the page selection screen after…

`acronym_dialog.py` and `acronym_data.py` - holds the code for the acronym page itself and a list of tuples used to quiz the user…

`questions_dialog.py` and `chat_window.py` - again holds the code for the questions page, with the addition of the text window chat which is imported in as an object…

`local_model.py` and `section_data.py` - two prompts and the ollama call, along with the course information used to inform the local model…

`notes_dialog.py` and `notes_sqlite_database.py` - includes the notes page itself, and every sql database queries it uses…

`qt_style_sheet.py` - a standard stylesheet…
## Approach to learning

Although the comptia exam uses a multiple choice format, this application has been designed to generate traditional written questions, through the use of the locally hosted model.

This was a deliberate choice. As by requiring written answers users are then encouraged to recall exactly what knowledge they have on the topic, in contrast to simply identifying the likeliest answer from the selection of options available.

The ai model’s response also provides generated feedback to the user, introducing additional information related to the topic being discussed. Inspiring more pattern based thinking by allowing users to recognise and understand the connections between different concepts. Therefore promoting an understanding of why an answer is correct rather than solely relying on memorising the entirety of the exam's topics.

Even within the page dedicated to acronym quizzing, where the questions are more binary in nature due to each having a correct or incorrect answer, a skip button has been implemented to provide additional learning functionality. Rather than simply moving onto the next question after a user's mistake, they are shown, alongside a correct answer, an explanation of what the acronym is representing in relation to the current topic.

## Ui design

The user interface of my application has been designed with the primary focus of prioritising ease of use and functionality over any sort of aesthetics. Ensuring that the users ability to navigate and interact with all of this program's features would never be hindered by an abundance of options. 

Instead, as this revision tool's purpose is to hold the users attention on actually learning. Any sort of decoration has been avoided and various options in the form of button rows have been kept well away from the focus of each of the pages.

Once the initial checks have been completed, and the user has continued through the start screen, which contains only a single button. The selection screen shows a vertical row of buttons, one for each of the core pages of my project. The acronym, notes and ai questions pages. Alongside a help button used to describe to the user what each page does.

Each of these options then opens up a new dialog/window on top of the selection screen, so that when any of these pages are closed, the user will automatically be returned to the selection screen. Ensuring that navigation throughout the project follows a very much one step in one step out design, so the user is never found lost.

The pages themselves all largely follow a very similar structure in terms of their ui design. With a main text area for the main content of the page, and a row of buttons along the bottom of the window, which supports important functionality for each of the windows.

There are minor differences when it comes to the layout of the notes window however, with a side bar list allowing the user to select a set of notes for display, and a top button row offering text editing tools, but again this row is kept well away from the main focus of the notes dialog.

But in each design, the common factor is clarity, and it is achieved through the use of a stylesheet. Applied at the start of the program, within `start_app_dialog.py` to the pyside6 framework as a whole.

Through this approach, the individual styling of widgets throughout the program is largely unnecessary, as it is all held within the single `qt_style_sheet.py` file. Causing the same fonts, button styling and message box sizes and designs to be kept constant throughout the application. Keeping everything consistent with the goal of promoting clarity. As the user never has to re learn how a button or label appears when navigating throughout. 

## Application design

### Initial check

Before the main application interface is launched, this program runs a series of initial checks to establish whether or not two key aspects of its functionality are accessible.

The first check attempts to establish communication with the ollama api, by sending a request with the contents of “hello” specifically to the llama model. This is done to verify if a response is successfully returned. A failed response would be recognised by the raising of an error within the process, or through a returned empty string, which would signify a successful connection but a faulty generated reply.

The second check tries to access, and read from the `notes` table within the sqlite database. Named `comptia_notes.db` this file is, by design, created within the programs directory. And if neither it nor the table within can be found, the check is signalled as a failure also.

Both of these checks statuses will be delivered to the user of the program through a `qmessagebox` widget, explaining to the user exactly what is available. Importantly, while the missing database file would mean that there are no existing notes available to the user, this is to be expected the first time the application is being used. The user is simply informed that a database could not be read before the application is launched, with `comptia_notes.db` then being initialized as the program is launched. 

The absence of successful communication with the local ai model however, signified by the failure of this check, causes the application to instantly close after the user exits the displayed message box. As without access to the model, the ai questions page cannot function at all. So rather than launching an application with a lot of its core functionality missing, the user is informed and encouraged to make sure that the ollama program is installed and running, and that the llama model has been loaded before attempting to restart the program.

Note, the ollama python library has been included within `requirements.txt` and a detailed set of instructions has been included to direct the user on how to set up the ollama program.

### Acronym page

Within this page the user is presented with the main `qtextedit` window in which randomly acronyms, gathered from `acronym_data.py` are displayed. Each of these acronyms displayed by my program are highlighted in grey, to distinguish the text from the instructions at the top of the page, as well as the answer the user is to produce below.

The user can then type what they think the acronym shown stands for, pressing `enter` on the keyboard to submit. 

The submitted answer is then compared directly to its corresponding stored meaning within the `acronym_data.py` file. The collection and comparison within the program is made easy as the acronym itself, along with its meaning and a short explanation of what it is, are all stored within the same tuple.

Within this comparison, the capitalisation of both the stored answer and the submitted user reply are ignored, and hyphens are converted to spaces. This is simply done to avoid the users feeling cheated, as some capitalisation or hyphen usage can be very tricky and are not something the user will be tested on within the comptia exam. However the one exception to this is the “bios” acronym, as the forward slash is prominent in the expected format.

If the user has correctly identified the acronym, and the comparison is successful, a tick is displayed next to the submitted answer within the `qtextedit` window, and the next acronym is displayed instantly. An incorrect answer will simply remain within the window and the user is not progressed. Allowing the user to make further attempts, until either they can provide a correct answer, or alternatively choose to skip the question.

If the user is struggling to identify the current acronym, an alternative option to giving up is provided through the “skip” button. As by clicking this option at the bottom of the window, the user's attempt within the window is replaced with the correct answer, followed by a short explanation of the acronym in the context of the topic on the line below. A “reset” button is also provided, allowing the user to clear the current window of all questions, answers and attempts, for a fresh start. 

The decision to use a large `qtextedit` window with a text based approach, was a design decision, to create an interface that mimicked a text messaging like back and forth. Creating an experience close to a conversation, rather than a conventional quiz. The goal being to minimise distractions, and keep the users attention focused on recalling and understanding the terminology rather than anything else.

### Notes page

This notes window was intended to allow the user to record information/challenging topics that may require future revisiting. Designed to mimic a typical notepad application for windows or mac, the page is split into a sidebar list of saved notes on the left, and a larger text area on the right hand side for the user to write in.

The first line of the note written by the user is used as that notes title within the sidebar and within the sqlite database storing said data. Avoiding the need for a title field within the page, that would further reduce the amount of room the user has to compose their notes. Aligning with my user interface design philosophy. Note that, with the first line being treated as the title, all other text within the center `qtextedit` is treated as the body of the note.

When saved, the title and body are stored within separate columns of the `notes` table within the `comptia_notes.db` file. All of these titles, when queried from the database, are displayed as the text within the side list.

Each of these items also holds a unique auto incremented id, stored within the item using qt’s `userrole` system, which functions very much like a dictionary within each item of the list with a key/value. As when the user clicks on an item within the sidebar list, the program retrieves the clicked items id using the signal emitted by the user's action, which passes that item to my `note_selected` method. 

This accessed unique id is then used to retrieve said notes data, loaded from the database. Avoiding issues possibly caused by non unique titles, if title values were to be used to access a notes data.

Notes written within the text area window are also saved automatically whenever the user chooses to select a different note to view or edit. Or if a brand new note has been created, through the use of the “new note” button at the bottom row of the page. 

A save will also trigger a refresh of the sidebar, rebuilding the list to include all of the current notes within the database. This refresh can also be manually applied through the use of the “refresh” button, again at the bottom of the page. 

Additionally there is also a “delete” button, which has been designed to remove the currently selected note within the list. This action will only take place after the user has explicitly confirmed this action through the message box that appears, to prevent notes from being lost through an accidental click.

Lastly, along the top of this window sits a row of editing tools, each connected directly to the in build `qtextedit` methods for the text area. Allowing the user to use the tools undo, redo, cut, copy, paste and select all, without me having to design this functionality myself. 

### Ai questions page

The ai questions dialog was built in a very similar way to the acronym page, with a large `qtextedit` window in the center, as well as a row of vital buttons along the bottom.

On opening the page, the user is displayed a set of read only instructions at the very top of the `qtextedit` window.

The user is directed to choose a section through the use of the “select section" button, which when clicked opens a smaller dialog containing a `qcombobox` drop down list. This list contains a series of the section titles, all defined by the comptia core one syllabus. 

These section titles are taken directly from the `section_data.py` file and are collected through the `section_data` keys, which all hold their corresponding section topics as the value.

Once a section has been chosen, and the “okay” button has been clicked, the page is cleared using the `.clear` instance method for the `qtextedit` widget. After this the “next question” button is enabled, having previously been disabled up until this point, as a section/topic had not yet been selected by the user to allow a question to be generated.

This temporary selection dialog, after being closed, hands the result back, done through the “okay” button, as it is connected to the dialogs built in `accept` method.

On being accepted, the dialog returns true and my program is able to read the selected title using `current text` which is then passed to my `new_section_chosen` method for the text window. The title is stored within the windows instance and is importantly used later when feedback is requested.

To generate the initial question within the text window, the `insert_next_question` method is automatically called after a section has been selected, causing this generated question to appear almost instantly after a selection window has closed. At this point the `generate_question` method within the `local_model.py` file is called, and passed the now stored section title value. This function then randomly selects a topic within that section's topics data, stored again within the `section_data.py` file, builds a prompt, and returns two values within a tuple. These values being the text question generated by the local model and the topic title it had been written from. Both values are then stored within the text window instance, to be used later on when generating feedback in response to the user's answer to the question.

Note, further information on how the prompt was built is covered within the local ai section below.

On receiving a newly generated question, the page itself is first cleared then rebuilt. The original instructions are inserted again, remaining at the top of the page, and followed by the now stored generated question which is highlighted in grey. Below this question a “responce:” label is inserted, showing clearly to the user where to input their answer.

Only at this point is the page made editable to the user, through the use of the `set readonly(false)` instance method for the text area. As before, this value was made `true` to prohibit any text editing of the instructions, or the generated question displayed to the user. This was mostly done to avoid the causation of niche errors that could occur, due to the user accidentally altering the structure of the page.

Naturally because the "response:" label is required to be on the same line as the users typed answer, this part of the text area could not be made read only to prevent the user from removing or altering the label itself. To combat this problem, and to prevent the user from deleting this label, the `keypressevent` method of the text area or `qtextedit` widget is overridden.

Each time the user presses a key, while having focus on the text area, qt calls the widgets `keypressevent` method. By manually overriding this method, specific keys are then able to be given alternative behaviour. This is extremely similar to the use of the qt’s signal and slot system, but it's actually an event handler rather than a signal. For example, in this case, each time the backspace key is pressed the overridden method reads the contents of the window with the `topaintext` method and checks whether the last ten characters are the "response:" label. If so, the method will simply `return` rather than executing a backspace within the text area, so nothing is deleted. But once the user has typed any value past the initial label, the comparison of the last ten characters will no longer match, so the backspace will be executed as normal. Note that, every other key is passed to the default `keypressevent` of the `qtextedit` and will perform as normal.

It is also worth noting at this point, that both this page and the acronym page use the same `keypressevent` design to alter the behaviour of the `enter` key, again only when the users focus is on their corresponding `qtextedit` area. As rather than normally adding a new line to the text, it instead calls the pages submit method and `returns` which is how the user is able to utilise the key as a common submit button for each page. The acronym pages is exactly the same in its approach, but rather protects the “answer:” label, and also always moves the text cursor to the end of the text after each key press.

When the answer for this ai questions page is submitted, the final line of text within the window is taken, as the enter key is never pressed beforehand to create a new line. The response label is removed via an index on the first ten characters, leaving only the users answer. If this submission is empty, no action takes place. Otherwise, `generate_feedback` is called via the submission key press, and is given the current selected section title, the chosen topic title and the question and answer produced by the user. The section title and topic title, are used to access the same topic information within `section_data.py` and that accessed information is combined with the current question and the users response, to create a prompt delivered to the ai to generate a response.

This generated text response is inserted within the line beneath the users answer, and informs the user on the quality of their answer. This feedback is again highlighted with a grey background within the text area to highlight the text, and an additional line is inserted, informing the user to click the “next question” button when ready. The text area is importantly made read only once again, so to avoid anything being altered accidentally, until the user is ready to move onto the next question.

This next question button, located on the bottom row, triggers the `insert_next_question` method through the use of the signal and slot system. This method repeats the process above, generating another question using another random topic from the users selected section.

And if the user wants to revisit a different section at any point, they can select a new section through the use of the same “select section” button, which clears the text area and again restarts the process of inserting the instructions, and generating the initial question.

## Local ai

The local ai model itself is run through the use of ollama, which is a program that is designed to enable large language models to be downloaded and run on the users local machine. My developed application can then communicate with said model through the use of the installed ollama python library. Meaning that my application has access to the functionality of a large language model, without the need to send or receive information from an external service, or require an active internet connection.

The exact large language model being run is the llama 3.1 8b version which, as indicated by the 8b within the name, is the eight billion parameter version. Larger versions of llama 3.1 do exist, and offer better quality responses. However, with the requirement of 4.9 giga bytes of free disk memory already, opting for a larger model would add additional requirements that would not necessarily be justified, as the current results achieved through developmental testing have produced sufficiently accurate responses.

## Prompt building

Of course, for this project it was decided not to attempt to train a large language model using any course material, especially as that could possibly involve legal issues dependent on the source of the information. Instead it was determined that a prompt driven approach may be the best option.

The behaviour of a prompt driven model is naturally heavily dependent on the information provided, particularly within this circumstance in attempting to produce a specific type of formatted response, in either the form of a single question or feedback for the given answer.

Gathered course information for the various course sections is held within `section_data.py` in the form of a dictionary. With each section title holding a set of topic titles, which in turn hold short descriptions of the relevant course information.

An example of this is `section_data[“mobile device connectivity”][“bluetooth”]` which returns a description of what bluetooth as a technology actually is, and provides the model with a good indication of what the user should reply with, if asked a question on this topic.

So when an initial question is requested by the user, via the `generate_question` function in `local_model.py` a random topic is selected from the section chosen by the user. A prompt is then built using three key pieces of information explained below…

The first piece of information included within this prompt, is a set of instructions stored as a string within `local_model.py` called `initial_question_instructions`.

These instructions explain to the model that it is responsible for assisting the user to revise for the comptia exam, and that it must ask one exam styled question about a certain topic.

It is also explained that it must only ask the user about the exact information given, and that it must return a question without including the answer alongside it. 

By instructing the model to produce a single question as output based solely on the narrow topic information supplied by the application, the generated output of the model is then forced to stay within the relevant course material. 

The model's generated reply can then be displayed to the user unedited, as it is received, without the risk of any other advice or question answers being included.

The second, and third pieces of information supplied to the model, are the title of the chosen topic and its corresponding description.

The section title is the exact text selected within the drop down list, which is filled using the `section_data.py` keys on initialisation of the page. This selected title is stored within the text windows class instance to be used later when generating questions.

A topic title from within that section is then picked at random from the keys available using pythons `random.choice` which conveniently works only on lists. 

As the topic titles themselves are stored as the dictionaries keys, with their corresponding explanations stored as their values. By converting the dictionary into a list, the keys alone are the only values appended to the resulting list. Then allowing `random.choice` to be used to select one of the available topics.

The selected key is then used to retrieve the topic description from the original dictionary, supplying the model with now both a random topic title and its corresponding description, within the combined resulting prompt.

Once the combined prompt is built and ready, it is then passed to the `call_local_model` function, which facilitates communication with the local llama model, through again the use of the ollama python library included within requirements.

The prompt itself, as a string, is supplied within the `content field` of a dictionary, which is then placed inside of a list. Done so as a requirement of the api ollama chat, with the dictionary also containing a `role` field, to identify the sender.

What is returned by the model is a text string reply, which the `generate_questions` function then returns, to be displayed within the application. Also, importantly, this returned generated message and the topic title are both stored within the text windows class instance, as they are both required when building the feedback prompt.

This feedback prompt, designed to produce the feedback text response to the user's answer to the original question, is also combined separately through the `generate_feedback` function. As once the user has submitted their answer, this function is supplied with four values, in a section title, a topic title, the original generated question, and now the user's submitted answer.

Note, the two titles are then used to access the same topic information that the question was originally generated from.

The prompt starts with a second set of instructions, this time stored as `question_feedback_instructions` which instructs the model this time to speak directly to the user, and to comment on the answers accuracy. Along with this comment, the model is explicitly told to explain why it is that the answer is either correct or not, pointing out any important information that might have been missed by the user.

These instructions are then followed by the accessed topic description, the question and the given users answer, each with their own label to inform the model of their respective context.

Note, that including the topic description within the feedback prompt is extremely important, as without this information the model would have had to judge the answer using only the general knowledge available to it.

This can cause some issues as the comptia exam is often expecting certain key points or terms to be included within the answer, which are unfortunately overlooked when the model is relying solely on a more general understanding of the topic. But in supplying the original description once again, the model has the specific information required to access the users answer properly.

It is also important to note that both the requests made to the llama model, in either the initial question or the feedback prompt, are handled within the `call_local_model` function. Sent to ollama as a single message.

Neither of these requests require any sort of chat history. A deliberate design decision, as both of these prompts, as is explained above, are built with all of the information required to generate the correct response included. Keeping the overall processes relatively simple. And importantly avoided the potential issues that come with continually building/growing conversation prompts. Which can eventually overwhelm the llama model, or its context window, leading to the eventual deterioration of the generated responses produced.

## Database

The notes created by the user, as mentioned above, are stored within a local sqlite database file named `comptia_notes.db` within a table named `notes` which is the database's only table.

This single table approach was designed with simplicity in mind, holding only three columns. In the note’s title, an auto incrementing `id` and the `note` itself, which holds the actual text. The title of the note is the first line the user wrote, so the title and body are split apart when the note is saved, meaning that they will need to be combined again before the original note is to be displayed.

## Notes file

Everything related to the database is contained within the `notes_sqlite_database.py` file, so that the notes dialog never needs to contain any sql of its own.

The first function within this file is called `my_make_table` which is used to create the table if one does not already exist within the database. And is called from within main on the start of this program.The rest of the functions are only called from within the notes dialog. With the function `my_gather_notes` returning each note within the database as a list of dictionaries.

A query to the database requesting all three values of each row of data within the table is used to access each rows data. Each row is then returned as a tuple. With the function then looping through each of the rows one by one, building a dictionary with the keys of id, title and note. The respective data for all of these keys within the database are held as the value for each.

Once every row has been covered, the result is a list of dictionaries, containing the three entries. This list is then handed back to the notes dialog.

The function `my_new_note` is called by the dialog, when the user is creating a new fresh note within the user interface, done so through a button press.

The function itself then inserts a new row into the database with the title “untitled" and an empty body, as well as an auto incremented id. The function then returns this new id to the dialog.

The function `my_new_note` also calls `my_get_lastest_id` before completing, which reads each rows id value within the database until it reaches the last value. On each cycle of this loop, a variable is updated with the present rows id, so naturally, the variable will always result with the last rows id as long as the full database has been looped through. 

As the auto incremented assigned ids only ever increase, the last id belongs to a note that has just been inserted into the database. This newest id is then returned by this function as an int.

The `my_save_existing_note` function is given a notes id, title and body. Updating the row within the database that matches the id, with the updated values. Note, this function is called whenever the user decides to either switch the note displayed within the user interface or when a new note is created.

Lastly, `my_delete_current_note` instead removes the row with the given id, and is only carried out once the user has confirmed the request through a message box, within the ui.
