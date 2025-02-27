from telethon.custom import Message
from telethon.events import CallbackQuery
from random import randint, choice
from sqlalchemy import or_

from config.strings import Strings
from modules.handlers.utils import HandlerBase
from modules.handlers.app import client
from modules.handlers.buttons import CommandsOrText, InlineButtons, InlineButtonsData, InlineButtonString
from modules.database import Session, engine, User, Group, UserInGroup, Word, WordSaydGroupGame, GroupGame, UserStartGameInGroup, Stage
from modules.handlers.utils import is_group_admin, check_join, del_step
from modules.handlers.step import step_group_limit, Permission, Step
from config.config import BotConfig


class CallBackQueryGroupHandler(HandlerBase):
    
    @staticmethod
    async def user(event: CallbackQuery.Event) -> None:
        
        data = str(event.data.decode())

        with Session(engine) as session:

            user = session.query(User).filter_by(user_id=int(event.sender_id)).first()

            if not user:
                await event.answer(Strings.PLEASE_START_BOT)
                return
            elif not await check_join(event.sender_id):
                await event.answer(Strings.CHECK_PV)
                return

        match data:

            case data if data.startswith(InlineButtonsData.JOIN_GAME):
                
                game_id = int(data.split("_")[-1])

                with Session(engine) as session:

                    user_in_group = session.query(UserInGroup).join(User).join(Group).filter(User.user_id == event.sender_id, Group.group_id == event.chat_id).first()

                    if not user_in_group:
                        user = session.query(User).filter_by(user_id=event.sender_id).first()
                        group = session.query(Group).filter_by(group_id=event.chat_id).first()
                        user_in_group = UserInGroup(user=user, group=group)
                        session.add(user_in_group)
                        session.commit()

                    user_in_game = (
                        session.query(GroupGame)
                        .join(GroupGame.users_in_game)
                        .join(User)
                        .join(Group)
                        .filter(
                            UserStartGameInGroup.user_in_group_id == user_in_group.id,
                            Group.group_id == event.chat_id,
                            or_(
                                GroupGame.game_started == True,
                                GroupGame.id == game_id
                            )
                        )
                        .count()
                    )

                    if not user_in_game:
                        
                        add = UserStartGameInGroup(user_in_group=user_in_group, group_game_id=game_id)
                        session.add(add)
                        session.commit()
                        session.close()

                        users = (
                            session.query(UserStartGameInGroup)
                            .filter(UserStartGameInGroup.group_game_id == game_id)
                            .all()
                        )

                        users = [user.user_in_group.user.user_id for user in users]
                        
                        await event.edit(await Strings.game_group_started(users), buttons=InlineButtons.group_game(game_id))


                    else:
                        await event.answer(Strings.YOU_IN_GAME)
                    
            case data if data.startswith(InlineButtonsData.LEFT_GAME):

                game_id = int(data.split("_")[-1])

                with Session(engine) as session:

                    user_in_group = session.query(UserInGroup).join(User).join(Group).filter(User.user_id == event.sender_id, Group.group_id == event.chat_id).first()

                    if not user_in_group:
                        await event.answer(Strings.YOU_NOT_IN_GAME)
                        return
                    
                    user_in_game = (
                        session.query(UserStartGameInGroup)
                        .join(GroupGame)
                        .join(User)
                        .join(Group)
                        .filter(
                            UserStartGameInGroup.user_in_group_id == user_in_group.id,
                            Group.group_id == event.chat_id,
                            GroupGame.id == game_id
                        )
                        .first()
                    )                    

                    if user_in_game:
                        session.delete(user_in_game)
                        session.commit()
                        
                        users = (
                            session.query(UserStartGameInGroup)
                            .filter(UserStartGameInGroup.group_game_id == game_id)
                            .all()
                        )

                        users = [user.user_in_group.user.user_id for user in users]

                        await event.edit(await Strings.game_group_started(users), buttons=InlineButtons.group_game(game_id))
                    else:
                        await event.answer(Strings.YOU_NOT_IN_GAME)
                    
            case data if data.startswith(InlineButtonsData.START_GAME_GROUP):

                game_id = int(data.split("_")[-1])
                
                with Session(engine) as session:

                    game = session.query(GroupGame).filter_by(id=game_id).first()
                    
                    if not game:
                        await event.answer(Strings.RESTART_GAME)
                        await event.delete()
                        return
                    
                    elif len(game.users_in_game) <= 0:
                        await event.answer(Strings.NOT_PLAYER)
                        return
                    elif await is_group_admin(event.chat_id, event.sender_id) or game.game_creator.user_id == event.sender_id:

                        for user in game.users_in_game:

                            check_user = (
                                session.query(UserStartGameInGroup)
                                .join(GroupGame)
                                .filter(UserStartGameInGroup.user_in_group == user.user_in_group, GroupGame.game_started == True)
                                .first()
                            )

                            if check_user:
                                session.delete(user)
                                continue
                            
                            limits: list = step_group_limit.get(int(user.user_in_group.user.user_id), [])
                            obj = Permission(PART=Step.GET_WORD_GROUP_GAME, GAME_ID=int(game_id), GAME_GROUP=event.chat_id)
                            limits.append(obj)
                            step_group_limit[int(user.user_in_group.user.user_id)] = limits
                        
                        for word in game.stage.stage_words:
                            add_word = WordSaydGroupGame(game=game, word=word)
                            session.add(add_word)

                        game.game_started = True
                        session.commit()
                        
                        
                        await event.edit(Strings.show_stage(game.stage), buttons=InlineButtons.group_started_game(game_id))
                    else:
                        await event.answer(Strings.NOT_ACCESS)


    @staticmethod
    async def admin(event: CallbackQuery.Event) -> None:
        pass


    @staticmethod
    async def cancel_or_help_group_game(event: CallbackQuery.Event) -> None:

        data = str(event.data.decode())

        if data.startswith(InlineButtonsData.CANCEL_GAME_GROUP):
                
            game_id = int(data.split("_")[-1])
            
            with Session(engine) as session:

                game = session.query(GroupGame).filter_by(id=game_id).first()

                if game and (await is_group_admin(event.chat_id, event.sender_id) or game.game_creator.user_id == event.sender_id):

                    for word in game.words_sayd:
                        session.delete(word)
                    for i in game.users_in_game:
                        session.delete(i)
                        del_step(user_id=i.user_in_group.user.user_id, in_pv=False, game_id=int(game_id))
                    session.delete(game)
                    
                    session.commit()
                    await event.edit(Strings.GROUP_GAME_CANCELED)

                else:
                    await event.answer(Strings.NOT_ACCESS)
        
        elif data.startswith(InlineButtonsData.HELP_WORD_STRING_GROUP):

            with Session(engine) as session:

                    user = session.query(User).filter_by(user_id=event.sender_id).first()

                    if user.balance < BotConfig.DEFAULT_HELP_WORD_STRING_PRICE:
                        await event.answer(Strings.NO_BALANCE(BotConfig.DEFAULT_HELP_WORD_STRING_PRICE))
                        return
                    
                    game_id = int(data.split('_')[-1])

                    group_game = session.query(GroupGame).filter_by(id=game_id).first()

                    words_not_sayd = session.query(WordSaydGroupGame).join(GroupGame).filter(WordSaydGroupGame.is_sayed == False).all()

                    if not group_game:
                        await event.answer(Strings.RESTART_GAME)
                        await event.delete()
                        return

                    words_not_sayd = set(map(lambda x: x.word.word, words_not_sayd))

                    random_word = choice(list(words_not_sayd))

                    if random_word:
                        await event.answer(random_word)
                        user.balance = user.balance - BotConfig.DEFAULT_HELP_WORD_STRING_PRICE
                        session.commit()
                        return
                    return
       

class NewMessageGroupHandler(HandlerBase):

    @staticmethod
    async def user(event: Message) -> None:
        
        command = str(event.message.message)

        match(command):

            case command if command in CommandsOrText.NEW_GAME_COMMANDS_LIST:
                
                with Session(engine) as session:

                    group = session.query(Group).filter_by(group_id=int(event.chat_id)).first()

                    if not group:
                        group = Group(group_id=int(event.chat_id))
                        session.add(group)
                        session.commit()

                    stages_count = session.query(Stage).count()
                    if stages_count < 1:
                        await event.reply(Strings.TRY_AGIEN)
                        return
                    
                    game_creator = session.query(User).filter_by(user_id=int(event.sender_id)).first()

                    if not game_creator:
                        await event.reply(Strings.PLEASE_START_BOT)
                        return
                    elif not await check_join(event.sender_id):
                        await event.reply(Strings.CHECK_PV)
                        return
                    
                    stage = session.query(Stage).filter_by(id=randint(1, stages_count)).first()    

                    game_info_message = await event.reply(Strings.PLEASE_WAIT)                    

                    create_game = GroupGame(group=group, stage=stage, game_creator=game_creator, stage_status_message_id=game_info_message.id)
                    session.add(create_game)
                    session.commit()

                    await game_info_message.edit(await Strings.game_group_started(None), buttons=InlineButtons.group_game(create_game.id))

            case command if command in CommandsOrText.GROUP_STATS:
                
                with Session(engine) as session:
                    members = (
                        session.query(UserInGroup)
                        .join(Group)
                        .filter(Group.group_id == event.chat_id)
                        .order_by(-UserInGroup.point_in_group)
                        .limit(10)
                        .all()
                    )

                    await event.reply(await Strings.best_members_in_group(members))

            case command if command in CommandsOrText.HELP:
                
                await event.reply(Strings.GROUP_HELP, link_preview=False)

    @staticmethod
    async def admin(event: Message) -> None:
        pass


class NewMessageGetInformationGroupHandler(HandlerBase):

    @staticmethod
    async def user(event: Message) -> None:
        
        info: Permission = step_group_limit.get(event.sender_id)

        if not info:
            del_step(user_id=event.sender_id, in_pv=False, group_id=event.chat_id)
            return
        
        for i in info:
            if i.GAME_GROUP == event.chat_id:
                info = i
                break
        else:
            del_step(event.sender_id, in_pv=False, group_id=event.chat_id)

        match (info.PART):

            case Step.GET_WORD_GROUP_GAME:

                word = str(event.message.message)

                with Session(engine) as session:

                    user_in_group = (
                        session.query(UserInGroup)
                        .join(User)
                        .join(Group)
                        .filter(User.user_id == event.sender_id, Group.group_id == event.chat_id)
                        .first()
                    )

                    if not user_in_group:
                        return
                    
                    user_in_game = session.query(UserStartGameInGroup).filter_by(group_game_id=info.GAME_ID).first()
                    
                    if not user_in_game:
                        return
                    

                    for i in user_in_game.group_game.stage.stage_words:

                        if word == i.word:

                            get_word = (
                                session.query(WordSaydGroupGame)
                                .filter_by(
                                    word=i, 
                                    game=user_in_game.group_game, 
                                )
                                .first()
                            )

                            if get_word:

                                if get_word.is_sayed:

                                    await event.reply(Strings.WORD_ALREADY_EXIST)
                                    return

                            
                                get_word.is_sayed = True
                                user_in_group.point_in_group += 1
                                user_in_group.user.groups_point += 1

                                session.commit()

                            words_sayd = session.query(WordSaydGroupGame).filter_by(game=user_in_game.group_game, is_sayed=True).all()
                            words_sayd = list(map(lambda word: word.word.word, words_sayd))

                            group_game: GroupGame = user_in_game.group_game
                            
                            info_message = await client.get_messages(event.chat, ids=group_game.stage_status_message_id)

                            if not info_message:

                                info_message = await event.respond(Strings.show_stage(i.stage, word_sayd=words_sayd), buttons=InlineButtons.group_started_game(game_id=group_game.id))
                                group_game.stage_status_message_id = info_message.id
                            
                            if len(words_sayd) == len(i.stage.stage_words): # end game

                                await info_message.edit(Strings.show_stage(i.stage, word_sayd=words_sayd, show_words=True), buttons=None)

                                for word in user_in_game.group_game.words_sayd:
                                    session.delete(word)
                                
                                for user in user_in_game.group_game.users_in_game:
                                    
                                    session.delete(user)
                                    del_step(user_id=user.user_in_group.user.user_id, in_pv=False, game_id=group_game.id)
                                
                                session.delete(group_game)
                                show_words = True

                            else: # not end
                                show_words = False

                                await info_message.edit(Strings.show_stage(i.stage, word_sayd=words_sayd, show_words=True), buttons=InlineButtons.group_started_game(group_game.id))

                                # edit main message
                            
                            session.commit()
                            await event.respond(
                                message=Strings.show_stage(i.stage, word_sayd=words_sayd, show_words=show_words, word=word if not show_words else None), 
                                reply_to=info_message
                            )
                            
                            break
                    
                    session.commit()


    @staticmethod
    async def admin(event: Message) -> None:
        pass
