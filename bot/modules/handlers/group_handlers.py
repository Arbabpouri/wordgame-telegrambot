from telethon.custom import Message
from telethon.events import CallbackQuery
from random import randint

from config import Strings
from modules.handlers.utils import HandlerBase
from modules.handlers.app import client
from modules.handlers.buttons import CommandsOrText
from modules.database import Session, engine, User, Group, UserInGroup, Word, WordSaydGroupGame, GroupGame, UserStartGameInGroup, Stage
from modules.handlers.utils import is_group_admin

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
                
                if not await is_group_admin(event.chat_id, event.sender_id): return

                with Session(engine) as session:
                    stages_count = session.query(Stage).count()
                    stage = session.query(Stage).filter_by(id=randint(0, stages_count)).first()
                    if not stage:
                        await event.reply(Strings.TRY_AGIEN)
                        return
                    
                    group = session.query(Group).filter_by(group_id=int(event.chat_id)).first()

                    if not group:
                        group = Group(group_id=int(event.chat_id))

                    create_game = GroupGame(group=group, stage=stage)
                    session.add_all((group, create_game))
                    session.commit()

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