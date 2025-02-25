from telethon.types import PeerUser, PeerChannel, ChannelParticipantsAdmins
from telethon.tl.functions.channels import GetParticipantRequest, GetParticipantsRequest
from telethon.errors import FloodWaitError, UserNotParticipantError, ChatAdminRequiredError, ChannelPrivateError
from typing import Iterable, Any
from abc import ABC, abstractmethod
from asyncio import sleep
from modules.database import Session, engine, User, Configs, Channel, Group, UserInGroup
from modules.handlers.app import client
from modules.handlers.step import step_limit, step_group_limit
from modules.handlers.buttons import UrlButtons
from config.config import BotConfig
from config.strings import Strings


async def check_join(user_id: int, invited_by_user_id: int | None = None) -> bool:

    with Session(engine) as session:
        channels = session.query(Channel).all()

        if not channels:
            return True

        not_joined = []
        not_admin = []

        for channel in channels:

            try:

                await client(GetParticipantRequest(PeerChannel(channel.channel_id), PeerUser(int(user_id))))

            except UserNotParticipantError:
                not_joined.append(channel)
            
            except (ChatAdminRequiredError, ChannelPrivateError):
                not_admin.append(channel)
                session.delete(channel)

            except Exception as e:
                print(e)
                return True
        
        session.commit()

        for channel in not_admin:
            try:
                await client.send_message(PeerUser(BotConfig.CREATOR_USER_ID), message=Strings.channel_deleted(channel))
            except Exception as e:
                print(e)
        if not_joined:
            await client.send_message(PeerUser(user_id), Strings.JOIN_TO_CHANNELS, buttons=UrlButtons.channels_locked(not_joined, invited_by_user_id))
            return False
        return True


# function for add new users if not database
async def add_user(user_id: int, invited_by_user_id: int | None = None) -> None:
    
    with Session(engine) as session:

        is_joined = await check_join(user_id, invited_by_user_id)

        user = session.query(User).filter_by(user_id=int(user_id)).first()

        if not user:

            configs = session.query(Configs).first()
            user = User(user_id=int(user_id), balance=configs.entry_prize)
            
            if invited_by_user_id and str(invited_by_user_id).isnumeric():
                inviter_user = session.query(User).filter_by(user_id=int(invited_by_user_id)).first()
                if inviter_user:
                    user.invited_by = inviter_user.id
                    user.referral_active = False
                    if is_joined:
                        user.referral_active = True
                        inviter_user.balance += configs.referral_bonus
                        try:
                            await client.send_message(PeerUser(inviter_user.user_id), Strings.referral_bonus(user.user_id, configs.referral_bonus), parse_mode="html")
                        except Exception as e:
                            print(e)

            session.add(user)
            session.commit()
            return True
        
        elif user and user.referral_active == False and user.invited_by and is_joined:
            user.referral_active = True
            configs = session.query(Configs).first()
            inviter = session.query(User).filter_by(id=int(user.invited_by)).first()
            inviter.balance += configs.referral_bonus
            try:
                await client.send_message(PeerUser(inviter.user_id), Strings.referral_bonus(user.user_id, configs.referral_bonus), parse_mode="html")
            except Exception as e:
                print(e)
            session.commit()
            return True
        
        else:
            return is_joined
               

# del user from step
def del_step(user_id: int, in_pv: bool = True ,game_id: int | None = None, group_id: int | None = None) -> bool:

    if in_pv and int(user_id) in step_limit.keys():
        del step_limit[int(user_id)]
        return True
    
    elif not in_pv and int(user_id) in step_group_limit.keys():

        if game_id:

            for i in step_group_limit[int(user_id)]:
                if i.GAME_ID == game_id:
                    step_group_limit[int(user_id)].remove(i)
                    break
        
        elif group_id:
            for i in step_group_limit[int(user_id)]:
                if i.GAME_GROUP == group_id:
                    step_group_limit[int(user_id)].remove(i)
                    break

        else:
            del step_group_limit[int(user_id)]

        if not step_group_limit[int(user_id)]:
            del step_group_limit[int(user_id)]
                    
        return True
    
    return False


# send message to users function
async def send_to_users(users_id: Iterable[int], message: Any) -> int:
    secsess = 0

    for user in users_id:
        try:
            
            await client.send_message(entity=PeerUser(user), message=message)
            secsess += 1
            await sleep(0.3)
        except FloodWaitError as e:
            await sleep(e.seconds + 2)
        
        except Exception as e:
            print(e)
        
    return secsess


async def is_group_admin(group_id: int, user_id: int) -> bool:
    async for admin in client.iter_participants(group_id, filter=ChannelParticipantsAdmins):
        if user_id == admin.id: 
            return True 
    
    return False
        

class HandlerBase(ABC):

    @abstractmethod
    async def user(event) -> None:
        pass


    @abstractmethod
    async def admin(event) -> None:
        pass

