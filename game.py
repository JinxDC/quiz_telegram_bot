from constants import START_CALLBACK, MENU_TEXT, QUIZ_START_CALLBACK, QUIZ_END_CALLBACK, QUIZ_START_TEXT, QUIZ_END_TEXT, \
    QUIZ_QUESTIONS, FIRST_QUESTION_ANSWERS, SECOND_QUESTION_ANSWERS, FIRST_QUESTION_CORRECT_ANSWER, SECOND_QUESTION_CORRECT_ANSWER
from start import *
from keyboards import menu_keyboard, question_keyboard

def send_question(chat_id, q_index):
    answers = FIRST_QUESTION_ANSWERS if q_index == 0 else SECOND_QUESTION_ANSWERS
    bot.send_message(chat_id, f"{QUIZ_START_TEXT}\n{QUIZ_QUESTIONS[q_index]}",
                     reply_markup=question_keyboard(answers))

@bot.callback_query_handler(func=lambda call: True)
def quiz_handler(call):
    text = call.data
    chat_id = call.message.chat.id

    if text == START_CALLBACK:
        bot.send_message(chat_id, MENU_TEXT, reply_markup=menu_keyboard())

    elif text == QUIZ_START_CALLBACK:
        user_states[chat_id] = {"index": 0, "score": 0}
        send_question(chat_id, 0)


    elif text == QUIZ_END_CALLBACK:
        bot.send_message(chat_id, QUIZ_END_TEXT)
        user_states.pop(chat_id, None)

    elif chat_id in user_states:
        state = user_states[chat_id]
        q_index = state["index"]

        if q_index == 0:
            if text == FIRST_QUESTION_CORRECT_ANSWER:
                state["score"] += 1
        elif q_index == 1:
            if text == SECOND_QUESTION_CORRECT_ANSWER:
                state["score"] += 1

        state["index"] += 1
        if state["index"] < len(QUIZ_QUESTIONS):
            send_question(chat_id, state["index"])
        else:
            bot.send_message(chat_id, f"{QUIZ_END_TEXT}\nТы набрал {state['score']} из {len(QUIZ_QUESTIONS)}")
            del user_states[chat_id]

    bot.answer_callback_query(call.id)
