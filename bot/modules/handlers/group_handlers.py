from telethon.custom import Message
from telethon.events import CallbackQuery

from modules.handlers.utils import HandlerBase
from modules.handlers.app import client
from modules.handlers.buttons import CommandsOrText


class CallBackQueryGroupHandler(HandlerBase):
    
    @staticmethod
    async def user(event: CallbackQuery.Event) -> None:
        pass


    @staticmethod
    async def admin(event: CallbackQuery.Event) -> None:
        pass

class NewMessageGroupHandler(HandlerBase):

    @staticmethod
    async def user(event: Message) -> None:
        
        command = str(event.message.message)

        match(command):
            case command if command in CommandsOrText.NEW_GAME_COMMANDS_LIST:
                await event.reply("game started, please join")
                


    @staticmethod
    async def admin(event: Message) -> None:
        pass


class NewMessageGetInformationGroupHandler(HandlerBase):

    @staticmethod
    async def user(event: Message) -> None:
        pass


    @staticmethod
    async def admin(event: Message) -> None:
        pass