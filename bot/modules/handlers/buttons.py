from telethon import Button
from typing import List, Tuple, Iterable, Optional

from config.config import BotConfig
from modules.database.database import Session, Configs, engine, Channel, Stage, User

# region TextButton

class TextButtonsString:
    MY_ACCOUNT = "🔐| حساب من |🔐"
    # WITHDRAW = "💸| برداشت |💸"
    DEPOSIT_PANEL = "💳|افزایش موجودی|💳"
    RULES = "⚖️|قوانین|⚖️"
    HELP = "🕵️‍♂️|اموزش|🕵️‍♂️"
    CONTACT_US = "☎️|ارتباط با پشتیبانی|☎️"
    # TRON = "🪙|ترون|🪙"
    REFERRAL = "👥|زیر مجموعه گیری|👥"
    BACK_TO_START = "🔙|بازگشت به منو|🔙"
    ACCEPT = "✔|تایید|✔"
    GAME = "🎮| بازی |🎮"
    BESTS = "💥|نفرات برتر|💥"


class TextButtons:

    START_MENU = (
        (
            Button.text(text=TextButtonsString.GAME, resize=True, single_use=True),
        ),
        (
            Button.text(text=TextButtonsString.MY_ACCOUNT, resize=True, single_use=True),
            Button.text(text=TextButtonsString.DEPOSIT_PANEL, resize=True, single_use=True),
        ),
        (
            Button.text(text=TextButtonsString.HELP, resize=True, single_use=True),
            Button.text(text=TextButtonsString.BESTS, resize=True, single_use=True),
            Button.text(text=TextButtonsString.RULES, resize=True, single_use=True),
        ),
        (
            Button.text(text=TextButtonsString.CONTACT_US, resize=True, single_use=False),
        ),
    )

    DEPOSIT_PLAN = (
        (
            # Button.text(text=TextButtonsString.TRON, resize=True, single_use=True),
            Button.text(text=TextButtonsString.REFERRAL, resize=True, single_use=True),
        ),
        (
            Button.text(text=TextButtonsString.BACK_TO_START, resize=True, single_use=True),
        ),
    )

    ACCEPT = Button.text(text=TextButtonsString.ACCEPT, resize=True, single_use=True)


class CommandsOrText:
    NEW_GAME_COMMANDS_LIST = ("/start_game", "/start", "شروع بازی")
    GROUP_STATS = ("/stats", "آمار", "امار", "نفرات برتر", "برتر")
    HELP = ("/help", "help", "commands", "راهنما", "دستورات", "کمک")

# endregion

# region InlineButton

class InlineButtonsData:
    BOT_STATS = "BOT_STATS"
    ADMIN_SETTING_PANEL = "ADMIN_SETTING_PANEL"
    USER_SETTING_PANEL = "USER_SETTING_PANEL"
    CHANNEL_PANEL = "CHANNEL_PANEL"
    SEND_PANEL = "SEND_PANEL"
    CHANGE_CONFIGS = "CHANGE_CONFIGS"
    ADD_ADMIN = "ADD_ADMIN"
    DELETE_ADMIN = "DELETE_ADMIN"
    SHOW_ADMINS = "SHOW_ADMIN"
    ADD_CHANNEL = "ADD_CHANNEL"
    DELETE_CHANNEL = "DELETE_CHANNEL-"
    SEND_TO_USER = "SEND_TO_USER"
    SEND_TO_USERS = "SEND_TO_USERS"
    BAN_USER = "BAN_USER"
    UNBAN_USER = "UNBAN_USER"
    SHOW_USER_INFO = "SHOW_USER_INFO"
    CHANGE_RULES_TEXT = "CHANGE_RULES_TEXT"
    CHANGE_HELP_TEXT = "CHANGE_HELP_TEXT"
    CHANGE_ENTERY_PRIZE = "CHANGE_ENTERY_PRIZE"
    CHANGE_TRUST_CHANNEL = "CHANGE_TRUST_CHANNEL"
    CHANGE_REFERRAL_BONUS = "CHANGE_REFERRAL_BONUS"
    JOINED_IN_CHANNEL = "JOINED_IN_CHANNEL_"
    # ACC_PAY = "ACC_PAY_"
    # REJECT_PAY = "REJECT_PAY_"
    BACK_TO_ADMIN = "BACK_TO_ADMIN"
    # SEND_FACTOR = "SEND_FACTOR"
    ADD_STAGE = "ADD_STAGE_"
    SHOW_STAGES_ADMIN = "SHOW_STAGES_ADMIN_"
    SHOW_STAGE_ADMIN = "SHOW_STAGE_ADMIN_"
    SHOW_STAGES_USER = "SHOW_STAGES_USER_"
    SHOW_STAGE_USER = "SHOW_STAGE_USER_"

    GAME_WITH_BOT = "GAME_WITH_BOT"
    CANCEL = "CANCEL"
    JOIN_GAME = "JOIN_GAME_"
    LEFT_GAME = "LEFT_GAME_"
    START_STAGE = "START_STAGE_"
    START_GAME_GROUP = "START_GAME_GROUP_"
    CANCEL_GAME_GROUP = "CANCEL_GAME_GROUP_"
    HELP_WORD_STRING_GROUP = "HELP_WORD_STRING_GROUP_"
    HELP_WORD_STRING_PV = "HELP_WORD_STRING_PV"

    # acc_pay = lambda user_id: f"{InlineButtonsData.ACC_PAY}{user_id}"
    # reject_pay = lambda user_id: f"{InlineButtonsData.REJECT_PAY}{user_id}"
    help_word_string_group = lambda game_id: f"{InlineButtonsData.HELP_WORD_STRING_GROUP}{game_id}"
    join_game = lambda game_id: f"{InlineButtonsData.JOIN_GAME}{game_id}"
    left_game = lambda game_id: f"{InlineButtonsData.LEFT_GAME}{game_id}"
    cancel_game_group = lambda game_id: f"{InlineButtonsData.CANCEL_GAME_GROUP}{game_id}"
    start_game_group = lambda game_id: f"{InlineButtonsData.START_GAME_GROUP}{game_id}"
    delete_channel = lambda channel_id: f"{InlineButtonsData.DELETE_CHANNEL}{channel_id}"
    joined_in_channel = lambda user_id: f"{InlineButtonsData.JOINED_IN_CHANNEL}{user_id}"
    show_stage_admin = lambda stage: f"{InlineButtonsData.SHOW_STAGE_ADMIN}{stage}"
    show_stages_admin = lambda step = 1: f"{InlineButtonsData.SHOW_STAGES_ADMIN}{step}"
    show_stage_user = lambda stage: f"{InlineButtonsData.SHOW_STAGE_USER}{stage}"
    show_stages_user = lambda step = 1: f"{InlineButtonsData.SHOW_STAGES_USER}{step}"
    start_stage = lambda stage: f"{InlineButtonsData.START_STAGE}{stage}"
    edit_stage = lambda stage_id: f"{InlineButtonsData.ADD_STAGE}{stage_id}"


class InlineButtonString:
    BOT_STATS = "👥|امار ربات|👥"
    ADMIN_SETTING_PANEL = "👨🏻‍💻|مدیریت ادمین|🧑🏻‍💻"
    USER_SETTING_PANEL = "👀|مدیریت کاربران|👀"
    CHANNEL_PANEL = "🔐|مدیریت کانال ها|🔐"
    SEND_PANEL = "📨|بخش ارسال|📨"
    CHANGE_CONFIGS = "⚙️|تنظیمات|⚙️"
    ADD_ADMIN = "➕| افزودن ادمین"
    DELETE_ADMIN = "➖| حذف ادمین"
    SHOW_ADMINS = "👁| مشاهده ادمین ها"
    ADD_CHANNEL = "➕| افزودن کانال"
    DELETE_CHANNEL = "➖| حذف کانال"
    SEND_TO_USER = "✍🏻|پیام به کاربر|👤"
    SEND_TO_USERS = "✍🏻|پیام به کاربران|👥"
    BAN_USER = "❌| بن کردن کاربر"
    UNBAN_USER = "✅|  انبن کردن کاربر"
    SHOW_USER_INFO = "👀| مشخصات کاربر"
    CHANGE_RULES_TEXT = "⚙️| تغییر متن قوانین"
    CHANGE_HELP_TEXT = "⚙️| تغییر متن راهنما"
    CHANGE_ENTERY_PRIZE = "⚙️| تغییر هدیه استارت"
    CHANGE_TRUST_CHANNEL = "⚙️| تغییر کانال پشتیبانی"
    CHANGE_REFERRAL_BONUS = "⚙️| تغییر هزینه زیرمجموعه"
    JOINED_IN_CHANNEL = "تایید عضویت ✅"
    # ACC_PAY = "✅ تایید کردن"
    # REJECT_PAY = "❌ رد کردن"
    # SEND_FACTOR = "💳 ارسال رسید"
    MANAGE_STAGE = "🗂|نمایش مراحل|🗂"
    ADD_STAGE = "📂|افزودن مرحله|📝"
    NEXT_PAGE = "بعد⏩"
    BACK_PAGE = "🔙قبل"
    GAME_WITH_BOT = "🤖 بازی با ربات"
    START_STAGE = "‼ شروع مرحله ‼"
    EDIT_STAGE = "🔷 تغییر"
    CANCEL = "📛 پشیمان شدم 📛"
    HELP_WORD_STRING = "⚖ راهنمای یک کلمه"
    LAST_STAGE = "🧨 مرحله کنونی"
    BACK = "📍 | بازگشت"
    JOIN_GAME = "➕ منم بازی ➕"
    LEFT_GAME = "➖ بازی نمیکنم ➖"
    CANCEL_GAME_GROUP = "❌ کنسل کردن بازی ❌"
    START_GAME_GROUP = "✔ شروع کردن بازی ✔"
    STAGE_NUMBER = lambda number : f"⁉{number}"
    next_stage = lambda stage: f"⏭ مرحله {stage}"



class InlineButtons:

    BACK_TO_ADMIN = (
        Button.inline(text=InlineButtonString.BACK, data=InlineButtonsData.BACK_TO_ADMIN),
    )

    ADMIN_PANEL = (
        (
            Button.inline(text=InlineButtonString.BOT_STATS, data=InlineButtonsData.BOT_STATS),
        ),
        (
            Button.inline(text=InlineButtonString.ADMIN_SETTING_PANEL, data=InlineButtonsData.ADMIN_SETTING_PANEL),
            Button.inline(text=InlineButtonString.USER_SETTING_PANEL, data=InlineButtonsData.USER_SETTING_PANEL)
        ),
        (
            Button.inline(text=InlineButtonString.SEND_PANEL, data=InlineButtonsData.SEND_PANEL),
            Button.inline(text=InlineButtonString.CHANNEL_PANEL, data=InlineButtonsData.CHANNEL_PANEL)
        ),
        (
            Button.inline(text=InlineButtonString.MANAGE_STAGE, data=InlineButtonsData.show_stages_admin()),
        ),
        (
            Button.inline(text=InlineButtonString.CHANGE_CONFIGS, data=InlineButtonsData.CHANGE_CONFIGS),
        ),
    )

    ADMIN_SETTING = (
        (
            Button.inline(text=InlineButtonString.ADD_ADMIN, data=InlineButtonsData.ADD_ADMIN),
            Button.inline(text=InlineButtonString.DELETE_ADMIN, data=InlineButtonsData.DELETE_ADMIN)
        ),
        (
            Button.inline(text=InlineButtonString.SHOW_ADMINS, data=InlineButtonsData.SHOW_ADMINS),
        ),
        BACK_TO_ADMIN
    )

    USER_SETTING = (
        (
            Button.inline(text=InlineButtonString.BAN_USER, data=InlineButtonsData.BAN_USER),
            Button.inline(text=InlineButtonString.UNBAN_USER, data=InlineButtonsData.UNBAN_USER),
        ),
        (
            Button.inline(text=InlineButtonString.SHOW_USER_INFO, data=InlineButtonsData.SHOW_USER_INFO),
        ),
        BACK_TO_ADMIN
    )

    SEND_PANEL = (
        (
            Button.inline(text=InlineButtonString.SEND_TO_USER, data=InlineButtonsData.SEND_TO_USER),
            Button.inline(text=InlineButtonString.SEND_TO_USERS, data=InlineButtonsData.SEND_TO_USERS)
        ),
        BACK_TO_ADMIN
    )

    CONFIGS_PANEL = (
        (
            Button.inline(text=InlineButtonString.CHANGE_RULES_TEXT, data=InlineButtonsData.CHANGE_RULES_TEXT),
        ),
        (
            Button.inline(text=InlineButtonString.CHANGE_HELP_TEXT, data=InlineButtonsData.CHANGE_HELP_TEXT),
        ),
        (
            Button.inline(text=InlineButtonString.CHANGE_ENTERY_PRIZE, data=InlineButtonsData.CHANGE_ENTERY_PRIZE),
        ),
        (
            Button.inline(text=InlineButtonString.CHANGE_REFERRAL_BONUS, data=InlineButtonsData.CHANGE_REFERRAL_BONUS),
        ),
        (
            Button.inline(text=InlineButtonString.CHANGE_TRUST_CHANNEL, data=InlineButtonsData.CHANGE_TRUST_CHANNEL),
        ),
        BACK_TO_ADMIN
    )

    GAME_WITH_BOT = (
        Button.inline(text=InlineButtonString.GAME_WITH_BOT, data=InlineButtonsData.show_stages_user()),
    )

    BACK_TO_STAGES = (
        Button.inline(text=InlineButtonString.BACK, data=InlineButtonsData.show_stages_user()),
    )

    CANCEL = (
        Button.inline(text=InlineButtonString.CANCEL, data=InlineButtonsData.CANCEL)
    )

    next_stage = lambda stage: (
        Button.inline(text=InlineButtonString.next_stage(stage), data=InlineButtonsData.show_stage_user(stage))
    )

    start_stage = lambda stage: (
        (
            Button.inline(text=InlineButtonString.START_STAGE, data=InlineButtonsData.start_stage(stage)),
        ), 
        InlineButtons.BACK_TO_STAGES,
    )

    cancel_game_group = lambda game_id: Button.inline(text=InlineButtonString.CANCEL_GAME_GROUP, data=InlineButtonsData.cancel_game_group(game_id))

    PV_GAME_BUTTONS = (
        (
            Button.inline(text=InlineButtonString.HELP_WORD_STRING, data=InlineButtonsData.HELP_WORD_STRING_PV),
        ),
        (
            CANCEL,
        )
    )

    # SEND_FACTOR = (
    #     Button.inline(text=InlineButtonString.SEND_FACTOR, data=InlineButtonsData.SEND_FACTOR),
    # )


    # @staticmethod
    # def acc_reject_pay(user_id: int) -> Tuple[Tuple[Button]]:
    #     return (
    #         (
    #             Button.inline(text=InlineButtonString.ACC_PAY, data=InlineButtonsData.acc_pay(user_id)),
    #             Button.inline(text=InlineButtonString.REJECT_PAY, data=InlineButtonsData.reject_pay(user_id))
    #         ),
    #     )

    @staticmethod
    def group_game(game_id: int) -> Tuple[Tuple[Button]]:
        return (
            (
                Button.inline(text=InlineButtonString.JOIN_GAME, data=InlineButtonsData.join_game(game_id)),
                Button.inline(text=InlineButtonString.LEFT_GAME, data=InlineButtonsData.left_game(game_id)),
            ),
            (
                Button.inline(text=InlineButtonString.START_GAME_GROUP, data=InlineButtonsData.start_game_group(game_id)),
            ),
            (
                Button.inline(text=InlineButtonString.CANCEL_GAME_GROUP, data=InlineButtonsData.cancel_game_group(game_id)),
            ),
    )


    @staticmethod
    def group_started_game(game_id: int) -> Tuple[Tuple[Button]]:
        return (
            (
                Button.inline(text=InlineButtonString.HELP_WORD_STRING, data=InlineButtonsData.help_word_string_group(game_id=game_id)),
            ),
            (
                Button.inline(text=InlineButtonString.CANCEL_GAME_GROUP, data=InlineButtonsData.cancel_game_group(game_id)),
            ),
        )


    @staticmethod
    def channels_panel(channels: Iterable[Channel]) -> List[Tuple[Channel]]:
        
        buttons = []

        for channel in channels:
            buttons.append(
                (
                    Button.inline(text=InlineButtonString.DELETE_CHANNEL, data=InlineButtonsData.delete_channel(channel.channel_id)),
                    Button.url(text=channel.channel_name, url=channel.channel_url),
                )
            )

        buttons.append(
            (
                Button.inline(text=InlineButtonString.ADD_CHANNEL, data=InlineButtonsData.ADD_CHANNEL),
            )
        )
        buttons.append(InlineButtons.BACK_TO_ADMIN)

        return buttons


    @staticmethod
    def check_joined(user_id: int | None = None) -> Tuple[Button]:
        return Button.inline(text=InlineButtonString.JOINED_IN_CHANNEL, data=InlineButtonsData.joined_in_channel(user_id))
        

    @staticmethod
    def show_stages(user_id: int, step: Optional[int] = 1, admin_panel: Optional[bool] = True) -> list[list[Button]]:

        show_stage = InlineButtonsData.show_stage_admin if admin_panel else InlineButtonsData.show_stage_user
        show_stages = InlineButtonsData.show_stages_admin if admin_panel else InlineButtonsData.show_stages_user

        with Session(engine) as session:
            last_stage = session.query(User).filter_by(user_id=int(user_id)).first().stage
            stages = list(session.query(Stage).filter(Stage.id >= step, Stage.id <= step + BotConfig.PAGINATION).all())

        
        next_page = step + BotConfig.PAGINATION if len(stages) >= BotConfig.PAGINATION else 1
        stages = stages[: BotConfig.PAGINATION]
        
        buttons = []
        row = 0
        if stages:
            loop_step = BotConfig.PAGINATION_LIMIT_LINE if len(stages) >= BotConfig.PAGINATION_LIMIT_LINE else len(stages)

            for i in range(0, len(stages) + 1, loop_step):

                buttons.insert(row, [])
                stop = i + BotConfig.PAGINATION_LIMIT_LINE if i + BotConfig.PAGINATION_LIMIT_LINE <= len(stages) else len(stages)

                for j in range(i, stop):
                    buttons[row].append(
                        Button.inline(text=InlineButtonString.STAGE_NUMBER(stages[j].id), data=show_stage(stages[j].id))
                    )

                row += 1
            
        buttons.insert(row, [])
        if step != 1:
            buttons[row].append(
                Button.inline(text=InlineButtonString.BACK_PAGE, data=show_stages(step - BotConfig.PAGINATION))
            )
        if next_page != 1:
            buttons[row].append(
                Button.inline(text=InlineButtonString.NEXT_PAGE, data=show_stages(next_page))        
            )

        buttons.append(
            (
                Button.inline(text=InlineButtonString.LAST_STAGE, data=InlineButtonsData.show_stage_user(stage=last_stage)),
            )
        )
        
        if admin_panel:

            buttons.append(
                (
                    Button.inline(text=InlineButtonString.ADD_STAGE, data=InlineButtonsData.ADD_STAGE),
                )
            )
        
            buttons.append(InlineButtons.BACK_TO_ADMIN)

        
        return buttons


    @staticmethod
    def show_stage(stage_id: int) -> Tuple[Tuple[Button]]:
        return (
            (Button.inline(text=InlineButtonString.EDIT_STAGE, data=InlineButtonsData.edit_stage(stage_id=stage_id)),),
            InlineButtons.BACK_TO_ADMIN,
        )


# endregion

# region UrlButton


class UrlButtonString:
    CONTACT_US = "✍🏻| پیام به ادمین |✍🏻"
    TRUST_CHANNEL = "⁉| Support Channel |⁉"
    GAME_WITH_FRIENDS = "👥 بازی با دوستان"
    ADD_TO_GROUP = "🔷 اد کردن به گروه"


class UrlButtons:
    
    
    CONTACT_US = (
        (
            Button.url(text=UrlButtonString.CONTACT_US, url=f"t.me/{BotConfig.SUPPORT_USERNAME}"),
        ),
    )


    SELECT_GAME = (
        InlineButtons.GAME_WITH_BOT,
        (
            Button.url(text=UrlButtonString.ADD_TO_GROUP, url=f"https://t.me/{BotConfig.BOT_USERNAME}?startgroup=add"),
            Button.url(text=UrlButtonString.GAME_WITH_FRIENDS, url=f"https://t.me/{BotConfig.BOT_USERNAME}?startgroup=add"),
        )
    )

    @staticmethod
    def trust_channel() -> Tuple[Tuple[Button]]:
        with Session(engine) as session:
            info = session.query(Configs).first()
        
        return (
            (
                Button.url(text=UrlButtonString.TRUST_CHANNEL, url=info.trust_channel_url)
            ),
        )
    

    @staticmethod
    def channels_locked(channels: Iterable[Channel], invited_user_id: int | None = None) -> List[Tuple[Button]]:
        
        buttons = []

        for channel in channels:
            
            try:
                buttons.append((Button.url(text=channel.channel_name, url=channel.channel_url),))
            except Exception as e:
                print(e)

        buttons.append((InlineButtons.check_joined(invited_user_id),))

        return buttons


# endregion
