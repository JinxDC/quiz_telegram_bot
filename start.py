import telebot
import keyboards
import random
from constants import API_TOKEN, START_COMMAND, START_TEXT

user_states = {}
bot = telebot.TeleBot(API_TOKEN)

def get_chat_from_message(message):
    return message.chat

def get_id_from_chat(chat):
    return chat.id

def send_message(chat_id, text, keyboard=None):
    bot.send_message(chat_id, text, reply_markup=keyboard)

@bot.message_handler(commands=[START_COMMAND])
def start_game_message(message):
    chat = get_chat_from_message(message)
    chat_id = get_id_from_chat(chat)
    send_message(chat_id, START_TEXT, keyboards.start_keyboard())