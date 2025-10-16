from constants import HELP_COMMAND
from game import *

@bot.message_handler(commands = [HELP_COMMAND])
def help(message):
    send_message(message.chat.id, "Здрасте")



bot.infinity_polling()
#TODO: Написать тимплейт шаблон