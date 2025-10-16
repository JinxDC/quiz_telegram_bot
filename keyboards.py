import telebot
from constants import START_CALLBACK, JOIN_GAME_BUTTON, MENU_BUTTONS, QUIZ_START_CALLBACK, QUIZ_END_CALLBACK

def start_keyboard():
    keyboard = telebot.types.InlineKeyboardMarkup()
    button = telebot.types.InlineKeyboardButton(JOIN_GAME_BUTTON, callback_data = START_CALLBACK)
    keyboard.add(button)
    return keyboard

def menu_keyboard():
    keyboard = telebot.types.InlineKeyboardMarkup()
    buttons = []
    start_button = telebot.types.InlineKeyboardButton(MENU_BUTTONS[0], callback_data= QUIZ_START_CALLBACK)
    end_button = telebot.types.InlineKeyboardButton(MENU_BUTTONS[1], callback_data= QUIZ_END_CALLBACK)
    buttons.append(start_button)
    buttons.append(end_button)
    keyboard.add(*buttons)
    return keyboard

def question_keyboard(question_answers):
    keyboard = telebot.types.InlineKeyboardMarkup()
    buttons = [telebot.types.InlineKeyboardButton(text=answer, callback_data=answer) for answer in question_answers]
    keyboard.add(*buttons)
    return keyboard

