from telethon.custom import Message
from telethon.events import CallbackQuery
from telethon.types import PeerChannel, Channel as ChannelInstance
from telethon.tl.functions.channels import GetFullChannelRequest
from re import match
from random import choice
from modules.handlers.buttons import InlineButtonsData, InlineButtons, TextButtons, TextButtonsString, UrlButtons
from modules.database import User, Channel, Session, engine, Configs, Stage, Word, UserStageStart
from modules.handlers.app import client
from modules.handlers.step import Step, step_limit, Permission
from modules.handlers.utils import HandlerBase, send_to_users, del_step, add_user
from config.config import BotConfig
from config.strings import Strings


class CallBackQueryHandlers(HandlerBase):


    @staticmethod
    async def user(event: CallbackQuery.Event) -> None:

        try:

            data = str(event.data.decode())
            invited_by_user_id = None

            if data.startswith(InlineButtonsData.JOINED_IN_CHANNEL):
                
                invited_by = data.replace(InlineButtonsData.JOINED_IN_CHANNEL, '')
                data = InlineButtonsData.JOINED_IN_CHANNEL
                if invited_by.isnumeric():
                    invited_by_user_id = int(invited_by)

            if not await add_user(event.sender_id, invited_by_user_id):
                return
        
            match (data):

                case InlineButtonsData.JOINED_IN_CHANNEL:
                    await event.delete()
                    await client.send_message(event.chat_id, Strings.START_MENU, buttons=TextButtons.START_MENU)

                case InlineButtonsData.GAME_WITH_BOT:
                    with Session(engine) as session:
                        user = session.query(User).filter_by(user_id=int(event.sender_id)).first()
                        stage = session.query(Stage).filter_by(id=user.stage).first()
                        await event.edit(Strings.SELECT, buttons=InlineButtons.show_stages(user_id=event.sender_id, step=1, admin_panel=False))
                    
                case data if data.startswith(InlineButtonsData.START_STAGE):

                    stage_id = int(data.split('_')[-1])

                    with Session(engine) as session:

                        user = session.query(User).filter_by(user_id=int(event.sender_id)).first()

                        if user.stage < stage_id:
                            await event.answer(Strings.HIGH_LEVEL)
                            return
                        
                        for word in user.stage_start:
                            session.delete(word)
                        
                        stage = session.query(Stage).filter_by(id=stage_id).first()

                        for word in stage.stage_words:
                            user_start_stage = UserStageStart(user=user, stage=stage, word=word)
                            session.add(user_start_stage)

                        main_message = await event.edit(Strings.show_stage(stage, show_words=False), buttons=InlineButtons.PV_GAME_BUTTONS)

                        user.start_stage_text_id = main_message.id
                        session.commit()

                    step = Permission(PART=Step.START_STAGE)
                    step_limit[int(event.sender_id)] = step

                case data if data.startswith(InlineButtonsData.SHOW_STAGES_USER):
                    
                    step = int(data.split('_')[-1])
                    with Session(engine) as session:
                        user = session.query(User).filter_by(user_id=int(event.sender_id)).first()
                        

                        await event.edit(
                            Strings.select_stage(user.stage), 
                            buttons=InlineButtons.show_stages(user_id=event.sender_id, step=step, admin_panel=False)
                        )

                case data if data.startswith(InlineButtonsData.SHOW_STAGE_USER):
                    
                    stage_id = int(data.split("_")[-1])

                    with Session(engine) as session:

                        stage = session.query(Stage).filter_by(id=stage_id).first()
                        user = session.query(User).filter_by(user_id=int(event.sender_id)).first()

                        if user.stage < stage_id:
                            await event.answer(Strings.HIGH_LEVEL)

                        elif not stage:
                            await event.answer(Strings.NOT_FOUND)

                        else:
                            await event.edit(Strings.show_stage(stage), buttons=InlineButtons.start_stage(stage_id))


        except Exception as e:
            print(e)


    @staticmethod
    async def admin(event: CallbackQuery.Event) -> None:

        try:

            data = str(event.data.decode())

            match(data):

                case InlineButtonsData.BACK_TO_ADMIN:
                    await event.edit(Strings.BACKED, buttons=InlineButtons.ADMIN_PANEL)

                case InlineButtonsData.BOT_STATS:
                    with Session(engine) as session:
                        users = session.query(User).count()
                        channels = session.query(Channel).count()
                        stages = session.query(Stage).count()
                        words = session.query(Word).count()
                    
                    await event.answer(Strings.bot_stats(users, channels, stages, words), alert=True)

                case InlineButtonsData.ADMIN_SETTING_PANEL:
                    await event.edit(Strings.SELECT, buttons=InlineButtons.ADMIN_SETTING)

                case InlineButtonsData.USER_SETTING_PANEL:
                    await event.edit(Strings.SELECT, buttons=InlineButtons.USER_SETTING)

                case InlineButtonsData.CHANNEL_PANEL:
                    with Session(engine) as session:
                        channels = session.query(Channel).all()
                    await event.edit(Strings.SELECT, buttons=InlineButtons.channels_panel(channels))

                case InlineButtonsData.SEND_PANEL:
                    await event.edit(Strings.SELECT, buttons=InlineButtons.SEND_PANEL)

                case InlineButtonsData.SEND_TO_USER:
                    step = Permission(PART=Step.SEND_TO_USER)
                    step_limit[int(event.sender_id)] = step
                    await event.reply(Strings.ENTER_USER_ID)

                case InlineButtonsData.SEND_TO_USERS:
                    step = Permission(PART=Step.SEND_TO_USERS)
                    step_limit[int(event.sender_id)] = step
                    await event.reply(Strings.ENTER_MESSAGE)

                case InlineButtonsData.CHANGE_CONFIGS:
                    await event.edit(Strings.SELECT, buttons=InlineButtons.CONFIGS_PANEL)

                case InlineButtonsData.ADD_ADMIN | InlineButtonsData.DELETE_ADMIN:
                    step = Permission(PART=Step.ADD_ADMIN if data == InlineButtonsData.ADD_ADMIN else Step.DELETE_ADMIN)
                    step_limit[int(event.sender_id)] = step
                    await event.edit(Strings.ENTER_USER_ID)

                case InlineButtonsData.SHOW_ADMINS:
                    with Session(engine) as session:
                        admins = session.query(User).filter_by(is_admin=True).all()
                    await event.edit(Strings.show_admins(admins), buttons=InlineButtons.ADMIN_SETTING, parse_mode='html')

                case InlineButtonsData.ADD_CHANNEL:
                    step = Permission(PART=Step.ADD_CHANNEL)
                    step_limit[int(event.sender_id)] = step
                    await event.edit(Strings.ADD_CHANNEL)

                case data if data.startswith(InlineButtonsData.DELETE_CHANNEL):
                    channel_id = str(data).replace(InlineButtonsData.DELETE_CHANNEL, '')
                    with Session(engine) as session:
                        channel = session.query(Channel).filter_by(channel_id=int(channel_id)).first()

                        if channel:
                            session.delete(channel)
                            session.commit()
                            channels = session.query(Channel).all()
                            await event.edit(Strings.DELETED, buttons=InlineButtons.channels_panel(channels))

                case InlineButtonsData.BAN_USER | InlineButtonsData.UNBAN_USER:
                    step = Permission(PART=Step.BAN_USER if data == InlineButtonsData.BAN_USER else Step.UNBAN_USER)
                    step_limit[int(event.sender_id)] = step
                    await event.edit(Strings.ENTER_USER_ID)

                case InlineButtonsData.SHOW_USER_INFO:
                    await event.answer(Strings.NEW_UPDATE)

                case InlineButtonsData.CHANGE_ENTERY_PRIZE:
                    step = Permission(PART=Step.CHANGE_ENTERY_PRIZE)
                    step_limit[int(event.sender_id)] = step
                    await event.edit(Strings.ENTER_VALUE)

                case InlineButtonsData.CHANGE_REFERRAL_BONUS:
                    step = Permission(PART=Step.CHANGE_REFERRAL_BONUS)
                    step_limit[int(event.sender_id)] = step
                    await event.edit(Strings.ENTER_VALUE)

                case InlineButtonsData.CHANGE_HELP_TEXT:
                    step = Permission(PART=Step.CHANGE_HELP_TEXT)
                    step_limit[int(event.sender_id)] = step
                    await event.edit(Strings.ENTER_TEXT)

                case InlineButtonsData.CHANGE_RULES_TEXT:
                    step = Permission(PART=Step.CHANGE_RULES_TEXT)
                    step_limit[int(event.sender_id)] = step
                    await event.edit(Strings.ENTER_TEXT)

                case InlineButtonsData.CHANGE_TRUST_CHANNEL:
                    step = Permission(PART=Step.CHANGE_TRUST_CHANNEL)
                    step_limit[int(event.sender_id)] = step
                    await event.edit(Strings.ENTER_URL)

                case data if data.startswith(InlineButtonsData.SHOW_STAGES_ADMIN):
                    data = str(data)
                    step = int(str(data).split('_')[-1])

                    await event.edit(
                        Strings.SELECT, 
                        buttons=InlineButtons.show_stages(user_id=event.sender_id, step=step, admin_panel=True)
                    )

                case data if data.startswith(InlineButtonsData.SHOW_STAGE_ADMIN):
                    
                    data = str(data)
                    stage_id = int(str(data).split("_")[-1])

                    with Session(engine) as session:
                        stage = session.query(Stage).filter_by(id=stage_id).first()
                        if not stage:
                            await event.answer(Strings.NOT_FOUND)
                            return
                        
                        text = Strings.show_stage(stage, admin_panel=True)
                    
                        await event.edit(text, buttons=InlineButtons.show_stage(stage.id))
                        
                case data if data.startswith(InlineButtonsData.ADD_STAGE):

                    stage_id = data.split("_")[-1]

                    if stage_id:
                        last_stage = int(stage_id)
                    else:
                        with Session(engine) as session:
                            last_stage = session.query(Stage).order_by(Stage.id.desc()).first()
                            last_stage = last_stage.id if last_stage else 1
                    
                    await event.delete()

                    await client.send_message(
                        event.chat_id,
                        Strings.enter_words(last_stage),
                        buttons=TextButtons.ACCEPT
                    )

                    step = Permission(PART=Step.ADD_STAGE, WORDS=[])

                    if stage_id:
                        step.STAGE_ID = int(stage_id)

                    step_limit[int(event.sender_id)] = step
                
                

        except Exception as e:
            print(e)


    @staticmethod
    async def cancel_or_help_in_game(event: CallbackQuery.Event) -> None:

        data = str(event.data.decode())

        try:

            if  data == InlineButtonsData.CANCEL and del_step(event.sender_id):
                await event.edit(Strings.CANCELED, buttons=TextButtons.START_MENU)
            
            elif data == InlineButtonsData.HELP_WORD_STRING_PV:

                with Session(engine) as session:

                    user = session.query(User).filter_by(user_id=event.sender_id).first()

                    if user.balance < BotConfig.DEFAULT_HELP_WORD_STRING_PRICE:
                        await event.answer(Strings.NO_BALANCE(BotConfig.DEFAULT_HELP_WORD_STRING_PRICE))
                        return 

                    if not user.stage_start:
                        await event.answer(Strings.RESTART_GAME)
                        await event.delete()
                        return
                    
                    words_not_sayd = session.query(Word).join(UserStageStart).join(User).filter(UserStageStart.is_sayed == False, User.id == user.id).all()
                    
                    if not words_not_sayd:
                        return
                    
                    words_sayd = set(map(lambda x: x.word, words_not_sayd))

                    random_word = choice(list(words_sayd))

                    if random_word:

                        await event.answer(random_word)
                        user.balance = user.balance - BotConfig.DEFAULT_HELP_WORD_STRING_PRICE
                        session.commit()
                        return
                    
                    return

        except Exception as e:
            print(e)


class NewMessageHandlers(HandlerBase):

    @staticmethod
    async def user(event: Message) -> None:

        try:

            text = str(event.message.message)
            invited_by_user_id = None

            # this condition for get referraler user id
            if text.startswith("/start "):
                
                invited_by = text.replace("/start ", '')
                text = "/start"
                if invited_by.isnumeric():
                    invited_by_user_id = int(invited_by)

            if not await add_user(event.sender_id, invited_by_user_id):
                return
            
            match (text):

                case "/start":
                    del_step(event.sender_id)
                    await client.send_message(event.chat_id, Strings.START_MENU, buttons=TextButtons.START_MENU)

                case TextButtonsString.GAME:
                    await event.respond(Strings.SELECT, buttons=UrlButtons.SELECT_GAME)

                case TextButtonsString.RULES:
                    with Session(engine) as session:
                        config = session.query(Configs).first()
                    await client.send_message(entity=event.chat_id, message=config.rules_text, buttons=TextButtons.START_MENU)

                case TextButtonsString.HELP:
                    with Session(engine) as session:
                        config = session.query(Configs).first()
                    await client.send_message(entity=event.chat_id, message=config.trust_text, buttons=UrlButtons.trust_channel(), parse_mode="html")

                case TextButtonsString.CONTACT_US:
                    await client.send_message(entity=event.chat_id, message=Strings.CONTACT_US, buttons=UrlButtons.CONTACT_US)

                case TextButtonsString.MY_ACCOUNT:
                    with Session(engine) as session:
                        user = session.query(User).filter_by(user_id=int(event.sender_id)).first()
                        await client.send_message(entity=event.chat_id, message=Strings.my_account(user), buttons=TextButtons.START_MENU, parse_mode='html')

                case TextButtonsString.DEPOSIT_PANEL:
                    await client.send_message(entity=event.chat_id, message=Strings.SELECT, buttons=TextButtons.DEPOSIT_PLAN)

                case TextButtonsString.REFERRAL:
                    with Session(engine) as session:

                        user = session.query(User).filter_by(user_id=int(event.sender_id)).first()
                        configs = session.query(Configs).first()

                        message = await client.send_file(entity=event.chat_id, file=BotConfig.REFERRAL_IMAGE_ADDRESS, caption=Strings.referral_banner(event.sender_id, configs))
                        await client.send_message(entity=event.chat_id, message=Strings.referral_reply(user, configs), buttons=TextButtons.DEPOSIT_PLAN, reply_to=message)

                case TextButtonsString.BACK_TO_START:
                    await client.send_message(entity=event.chat_id, message=Strings.BACKED, buttons=TextButtons.START_MENU)

                case TextButtonsString.BESTS:
                    
                    with Session(engine) as session:
                        
                        users = session.query(User).order_by(-User.stage).order_by(-User.balance).order_by(-User.groups_point).limit(20).all()
                        await event.reply(await Strings.bests(users=users), link_preview=False)
        
        except Exception as e:
            print(e)


    @staticmethod
    async def admin(event: Message) -> None:

        try:
        
            match (str(event.message.message)):
                case "/admin" | "/panel":
                    await client.send_message(entity=event.chat_id, message=Strings.ADMIN_PANEL, buttons=InlineButtons.ADMIN_PANEL)

        except Exception as e:
            print(e)


    @staticmethod
    async def cancel(event: Message) -> None:

        try:
            if str(event.message.message) == "/cancel" and del_step(event.sender_id):    
                await event.reply(Strings.CANCELED, buttons=TextButtons.START_MENU)
        except Exception as e:
            print(e)


class NewMessageGetInformationsHandlers(HandlerBase):

    @staticmethod
    async def user(event: Message) -> None:

        try:
        
            info: Permission = step_limit.get(int(event.sender_id))

            if not info:
                return
            
            # this switch for get information
            
            match (info.PART):
                
                case Step.START_STAGE:

                    word = str(event.message.message)
                    with Session(engine) as session:

                        user = session.query(User).filter_by(user_id=int(event.sender_id)).first()

                        for i in user.stage_start:

                            if word == i.word.word:

                                if i.is_sayed:
                                    
                                    await event.reply(Strings.WORD_ALREADY_EXIST)
                                    return
                                
                                i.is_sayed = True

                                session.commit()
                                session.refresh(i)

                                words_sayd = session.query(UserStageStart).filter_by(user=user, is_sayed=True).all()
                                words_sayd = list(map(lambda word: word.word.word, words_sayd))

                                text = Strings.show_stage(i.word.stage, word_sayd=words_sayd)

                                info_message = await client.get_messages(event.chat, ids=user.start_stage_text_id)

                                if not info_message:

                                    info_message = await event.respond(Strings.show_stage(i.stage, word_sayd=words_sayd), buttons=InlineButtons.PV_GAME_BUTTONS)
                                    user.start_stage_text_id = info_message.id
                                    session.commit()

                                if len(words_sayd) == len(i.stage.stage_words):  # end game

                                    await info_message.edit(Strings.show_stage(i.stage, word_sayd=words_sayd, show_words=True), buttons=None)

                                    if i.stage_id == user.stage:

                                        user.balance += 1
                                        user.stage += 1
                                    
                                    text = Strings.NEXT_STAGE

                                    buttons = InlineButtons.next_stage(i.stage_id + 1)
                                    del_step(event.sender_id)
                                    
                                else: # not end

                                    text = Strings.show_stage(i.stage, word_sayd=words_sayd, show_words=False, word=word)
                                    buttons = None
                                    await info_message.edit(Strings.show_stage(i.stage, word_sayd=words_sayd, show_words=True), buttons=InlineButtons.PV_GAME_BUTTONS)
                                
                                await event.respond(
                                    message=text, 
                                    reply_to=info_message,
                                    buttons=buttons
                                )

                                break
                        
                        session.commit()
                                        
        except Exception as e:
            print(e)


    @staticmethod
    async def admin(event: Message) -> None:

        try:
        
            info = step_limit.get(int(event.sender_id))
            if not info:
                return
            
            match(info.PART):

                case Step.ADD_ADMIN | Step.DELETE_ADMIN:
                    user_id = str(event.message.message)

                    if user_id == str(event.sender_id):
                        await event.reply(Strings.NO_YOU)

                    elif user_id == str(BotConfig.CREATOR_USER_ID):
                        await event.reply(Strings.IS_CREATOR)

                    elif user_id.isnumeric():

                        with Session(engine) as session:
                            user = session.query(User).filter_by(user_id=int(user_id)).first()

                            if user:

                                if user.is_admin:

                                    if info.PART == Step.ADD_ADMIN:
                                        await event.reply(Strings.USER_EXIST)
                                    else:
                                        user.is_admin = False
                                        session.commit()
                                        await event.reply(Strings.DELETED, buttons=InlineButtons.ADMIN_SETTING)
                                        del_step(event.sender_id)
                                else:

                                    if info.PART == Step.ADD_ADMIN:
                                        user.is_admin = True
                                        session.commit()
                                        await event.reply(Strings.ADDED, buttons=InlineButtons.ADMIN_SETTING)
                                        del_step(event.sender_id)
                                    else:
                                        await event.reply(Strings.USER_NOT_EXIST)

                            else:
                                await event.reply(Strings.USER_NOT_EXIST)
                    else:

                        await event.reply(Strings.ENTER_NUMBER)

                case Step.ADD_CHANNEL:
                    if event.forward and (isinstance((channel := await event.forward.get_chat()), ChannelInstance)):
                        try:
                            if channel.admin_rights:
                                with Session(engine) as session:
                                    get_channel = session.query(Channel).filter_by(channel_id=channel.id).first()
                                    
                                    try:

                                        if not get_channel:
                                            channel_info = await client(GetFullChannelRequest(PeerChannel(int(channel.id))))
                                            add_channel = Channel(channel_id=int(channel.id), channel_name=channel.title, channel_url=channel_info.full_chat.exported_invite.link)
                                            session.add(add_channel)
                                            session.commit()
                                            del_step(event.sender_id)
                                            await event.reply(Strings.ADDED, buttons=InlineButtons.ADMIN_PANEL)
                                    
                                        else:
                                            await event.reply(Strings.CHANNEL_ALREADY_EXIST)

                                    except Exception as e:
                                        print(e)
                                        await event.reply(Strings.BOT_NOT_ADMIN)

                            else:
                                await event.reply(Strings.BOT_NOT_ADMIN)

                        except Exception as e:
                            print(e)
                            await event.reply(Strings.ERROR, buttons=InlineButtons.ADMIN_PANEL)
                            del_step(event.sender_id)
                    
                    else:
                        await event.reply(Strings.ADD_CHANNEL)

                case Step.BAN_USER | Step.UNBAN_USER:
                    user_id = str(event.message.message)
                    if user_id.isnumeric():
                        
                        with Session(engine) as session:
                            user = session.query(User).filter_by(user_id=int(user_id)).first()

                            if user:
                                
                                user.is_ban = True if info.PART == Step.BAN_USER else False
                                session.commit()
                                del_step(event.sender_id)
                                await event.reply(Strings.UPDATED, buttons=InlineButtons.USER_SETTING)

                            else:
                                await event.reply(Strings.USER_NOT_EXIST)

                    else:
                        await event.reply(Strings.ENTER_NUMBER)

                case Step.SEND_TO_USER:
                    user_id = str(event.message.message)

                    if user_id.isnumeric():
                        with Session(engine) as session:
                            user = session.query(User).filter_by(user_id=int(user_id)).first()
                        if user:
                            step = Permission(PART=Step.GET_MESSAGE, USER_ID=int(user_id))
                            step_limit[int(event.sender_id)] = step
                            await event.reply(Strings.ENTER_MESSAGE)
                        else:
                            await event.reply(Strings.USER_NOT_EXIST)

                    else:
                        await event.reply(Strings.ENTER_NUMBER)

                case Step.SEND_TO_USERS | Step.GET_MESSAGE:
                    
                    
                    if info.PART == Step.SEND_TO_USERS:
                        with Session(engine) as session:
                            users = session.query(User).all()
                            users = [user.user_id for user in users]

                    else:
                        users = (info.USER_ID, )
                    
                    del_step(event.sender_id)
                    await event.reply(Strings.SENDING, buttons=InlineButtons.SEND_PANEL)
                    sucsess = await send_to_users(users_id=users, message=event.message)
                    await event.reply(Strings.message_sended(success_num=sucsess))

                case Step.SHOW_USER_INFO:
                    await event.reply(Strings.NEW_UPDATE, buttons=InlineButtons.USER_SETTING)
                    del_step(event.sender_id)

                case Step.CHANGE_ENTERY_PRIZE | Step.CHANGE_REFERRAL_BONUS:
                    value = str(event.message.message)

                    if value.isnumeric():
                        
                        with Session(engine) as session:
                            configs = session.query(Configs).first()
                        
                            if info.PART == Step.CHANGE_ENTERY_PRIZE:
                                configs.entry_prize = int(value)
                            else:
                                configs.referral_bonus = int(value)
                            
                            session.commit()
                            del_step(event.sender_id)
                            
                            await event.reply(Strings.UPDATED, buttons=InlineButtons.CONFIGS_PANEL)

                    else:
                        await event.reply(Strings.ENTER_NUMBER)

                case Step.CHANGE_HELP_TEXT | Step.CHANGE_RULES_TEXT:
                    
                    text = str(event.message.message)

                    if len(text) <= BotConfig.TEXT_LONG:
                        
                        with Session(engine) as session:
                            
                            configs = session.query(Configs).first()

                            if info.PART == Step.CHANGE_HELP_TEXT:
                                configs.trust_text = text
                            else:
                                configs.rules_text = text
                            
                            session.commit()
                            del_step(event.sender_id)
                            await event.reply(Strings.UPDATED, buttons=InlineButtons.CONFIGS_PANEL)

                    else:

                        await event.reply(Strings.TEXT_IS_LONG)

                case Step.CHANGE_TRUST_CHANNEL:
                    text = str(event.message.message)
                    if match(r'^(?:https://telegram\.me/|https://t\.me/|t\.me/|telegram\.me/|@)[A-Za-z0-9_+]+', text):
                        with Session(engine) as session:
                            
                            configs = session.query(Configs).first()
                            if text.startswith("@"):
                                text = text.replace("@", "t.me/")
                            configs.trust_channel_url = text
                            session.commit()
                        
                        del_step(event.sender_id)
                        await event.reply(Strings.UPDATED, buttons=InlineButtons.CONFIGS_PANEL)
                    
                    else:
                        await event.reply(Strings.ENTER_URL)

                case Step.ADD_STAGE:

                    word = str(event.message.message)

                    if word == TextButtonsString.ACCEPT:
                        
                        if not step_limit.get(int(event.sender_id)).WORDS:
                            
                            await event.reply(Strings.CANCELED, buttons=TextButtons.START_MENU)
                            await event.respond(Strings.ADMIN_PANEL, buttons=InlineButtons.ADMIN_PANEL)
                            return

                        letters = []
                        words = []

                        for word in step_limit.get(int(event.sender_id)).WORDS:
                            word = list(word)

                            if word not in words: 
                                words.append(word)

                            for letter in word:
                                [letters.append(letter) for i in range(0, word.count(letter) - letters.count(letter))]

                        with Session(engine) as session:

                            if stage_id := step_limit.get(int(event.sender_id)).STAGE_ID:

                                stage = session.query(Stage).filter_by(id=stage_id).first()
                                stage.letters = '-'.join(letters)
                                
                                for word in stage.stage_words:
                                    session.delete(word)

                            else:

                                stage = Stage(letters='-'.join(letters))
                                session.add(stage)

                            step_limit.get(int(event.sender_id)).WORDS = None
                            words_for_save = []

                            for word in words:
                                word = ''.join(word)
                                words_for_save.append(Word(word=str(word), stage=stage))
                            
                            session.add_all(words_for_save)
                            session.commit()
                            await event.reply(Strings.STAGE_ADDED, buttons=InlineButtons.ADMIN_PANEL)
                            await event.reply(Strings.STAGE_ADDED, buttons=TextButtons.START_MENU)
                            del_step(event.sender_id)

                        return
                    step_limit.get(int(event.sender_id)).WORDS.append(word)
                    await event.reply(Strings.ADDED)
                    
        except Exception as e:
            print(e)
