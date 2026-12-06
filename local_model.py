import random, ollama # `ollama` included within `requirments.txt`

from section_data import section_data

initial_question_instructions = (
    "You are a teacher assisting a user to revising for the CompTIA A+ Core 1 exam.\n"
    "You must ask the user one exam style question about the descriped topic below.\n"
    "Only ask about things from the information given.\n"
    "Reply with the question only. Do not include the answer.\n\n"
)

question_feedback_instructions = (
    "You are a teacher assisting a user in revising for the CompTIA A+ Core 1 exam.\n"
    "You are talking directly to the user, so speak to them as 'you'.\n"
    "Comment on how accurate the answer the user has provided is, and also explain why.\n"
    "Use the section information below to give the right answer.\n"
    "And point out anything important they have missed.\n"
    "Keep it short. Do not ask a new question.\n\n"
)


def generate_question(section_title):

    dict_of_topics = section_data[section_title]
    # `section_title` is selected by the user...

    topic_list = list(dict_of_topics)
    # converted for `random.` to work

    random_topic_key = random.choice(topic_list)
    # only keys now exist within the new list...

    topic_data = dict_of_topics[random_topic_key]
    topic_title = random_topic_key

    prompt = initial_question_instructions

    prompt += f"Topic to test: {topic_title}\n"

    prompt += f"Areas this topic covers: {topic_data}\n\n"

    produced_question_text = call_local_model(prompt)

    return produced_question_text, topic_title


def generate_feedback(section_title, topic_title, question_asked, users_answer):

    topic_data = section_data[section_title][topic_title]
    # (key) `topic_title` used to access its (value) data
    # check `section_data.py` to understand
    prompt = question_feedback_instructions

    prompt += f"What this topic covers: {topic_data}\n\n"

    prompt += f"Question you asked the user: {question_asked}\n\n"

    prompt += f"The users answer: {users_answer}\n\n"

    model_response = call_local_model(prompt)

    return model_response


def call_local_model(prompt_text):

    user_message = {"role": "user", "content": prompt_text}
    # this specific formatting requried for ollama usage...

    # note: reequired for ollamas api, not the illama model

    messages = [user_message]
    # list formatting also...

    local_model_response = ollama.chat(
        model = "llama3.1:8b",
    # found via: `ollama list`
        messages = messages,
    )

    reply_message = local_model_response["message"]
    produced_reply_text = reply_message["content"]

    return produced_reply_text