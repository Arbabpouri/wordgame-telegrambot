import logging
import os
from telethon.events import NewMessage, CallbackQuery
from modules import (
    NewMessageHandlers, 
    CallBackQueryHandlers, 
    NewMessageGetInformationsHandlers, 
    NewMessageGetInformationGroupHandler, 
    NewMessageGroupHandler,
    CallBackQueryGroupHandler
    
)
from modules.handlers.app import client
from modules.handlers.rules import *
from modules.database import default_data, create_table, clear_data

def main():

    # for log.txt
    logging.basicConfig(filename="log.txt", filemode="a",format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
    logger = logging.getLogger(__name__)

    # group chat handlers
    client.add_event_handler(callback=NewMessageGetInformationGroupHandler.user, event=NewMessage(func=get_information_user_group))
    client.add_event_handler(callback=NewMessageGroupHandler.user, event=NewMessage(func=user_move_text_group))
    client.add_event_handler(callback=CallBackQueryGroupHandler.user, event=CallbackQuery(func=user_move_inline_group))
    client.add_event_handler(callback=CallBackQueryGroupHandler.cancel_or_help_group_game, event=CallbackQuery())

    # client.add_event_handler(callback=CallBackQueryGroupHandler.admin, event=NewMessage(func=user_move_text_group))
    

    # private chat hendlers
    client.add_event_handler(callback=CallBackQueryHandlers.cancel_or_help_in_game, event=CallbackQuery(func=lambda e: e.is_private))
    client.add_event_handler(callback=NewMessageHandlers.cancel, event=NewMessage(func=lambda e: e.is_private))
    client.add_event_handler(callback=NewMessageGetInformationsHandlers.user, event=NewMessage(func=get_informations_user))
    client.add_event_handler(callback=NewMessageGetInformationsHandlers.admin, event=NewMessage(func=get_informations_admin))
    client.add_event_handler(callback=NewMessageHandlers.user, event=NewMessage(func=user_move_text))
    client.add_event_handler(callback=NewMessageHandlers.admin, event=NewMessage(func=admin_move_text))
    client.add_event_handler(callback=CallBackQueryHandlers.user, event=CallbackQuery(func=user_move_inline))
    client.add_event_handler(callback=CallBackQueryHandlers.admin, event=CallbackQuery(func=admin_move_inline))

    print("Bot Runned")

    # run bot
    client.run_until_disconnected()

# for create database and add default data
def check_db() -> None:

    default_data()
        
    if not os.path.exists(r"./database.db"):
        create_table()
        default_data()
    else:
        clear_data()

if __name__ == '__main__':

    try:
        check_db() # check database
        main() # create handler and run bot
    except Exception as e:
        print("Error in run boot :", e)

