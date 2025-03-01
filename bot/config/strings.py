from telethon.types import PeerUser
from typing import Iterable
from random import shuffle
from modules.database import User, Configs, Channel, Stage, UserInGroup
from modules.handlers.app import client
from modules.handlers.buttons import CommandsOrText
from config.config import BotConfig

class Strings:
    NEXT_STAGE = "🎉 تبریک شما این مرحله رو با موفقیت رد کردید و به مرحله بعد راه یافتید\nهمچنین یدونه بادومم جایزه گرفتی 🥜"
    TRY_AGIEN = "⁉♻ مشکلی پیش امد مجدد درخواست دهید"
    BAD_WORD = "❌ اشتباه است, بیشتر تلاش کن"
    HIGH_LEVEL = "❌ مرحله بالاست و شما به آن نرسیده اید"
    START_MENU = "🔹 سلام به ربات خوش اومدی, از منوی زیر انتخاب کن :"
    ADMIN_PANEL = "💢 به پنل ادمین خوش آمدید"
    CONTACT_US = "💬 تنها جهت پیگیری برداشتتان پیام دهید👇"
    SELECT = "⭕️ یک مورد را انتخاب کنید👇"
    BACKED = "🔙 بازگشتید"
    NEW_UPDATE = "💭 در اپدیت های بعدی اضافه میشود"
    CANCEL =  "📍 برای کنسل کردن از /cancel استفاده کنید"
    CANCELED = "❤ عملیات با موفقیت کنسل شد"
    DELETED = "❌ با موفقیت حذف شد"
    ADDED = "✅ با موفقیت اضافه شد"
    NO_YOU = "⛔ نمیتوانید روی خود کاری کنید"
    IS_CREATOR = "⛔ ایشان سازنده ربات است"
    USER_EXIST = "👤 این شخص در لیست وجود دارد"
    USER_NOT_EXIST = "👤 این شخص در لیست وجود ندارد, دقت کنید"
    ENTER_USER_ID = f"🔢 لطفا ایدی عددی را ارسال کنید\n\n{CANCEL}"
    ENTER_TEXT = f"📜 لطفا متن را ارسال کنید : \n\n{CANCEL}"
    ENTER_VALUE = f"📊 لطفا مقدار را وارد کنید : \n\n{CANCEL}"
    ADD_CHANNEL = f"📌 لطفا ابتدا ربات را در کانال ادمین کرده و سپس یک پیام از کانال برای ربات فورارد کنید \n\n {CANCEL}"
    ENTER_URL = f"🔑 لطفا لینک را ارسال کنید : \n\n{CANCEL}"
    PLEASE_START_BOT = "⚠ باید اول ربات را استارت کند"
    ENTER_NUMBER = "⛔ فقط مقدار عددی وارد کنید ⛔"
    RESTART_GAME = "📌 بازی پاک شده است لطفا مجدد درخواست بدهید"
    BOT_NOT_ADMIN = "🤖 ربات ادمین نیست"
    CHECK_PV = "⁉ لطفا پیوی ربات را چک کنید و عضو کانال های اسپانسر شوید"
    ERROR = "⁉💔 مشکلی پیش امد لطفا مجدد تلاش کنید و اگر چندمین بار است این پیام را میبینید به برنامه نویس گزارش کنید"
    UPDATED = "💥 اپدیت شد"
    TEXT_IS_LONG = "❌ تعداد کاراکتر های ارسالی زیاد است لطفا کوتاه تر کنید"
    ENTER_MESSAGE = "💎 لطفا پیام خود را ارسال کنید"
    SENDING = "📌 درحال ارسال . . ."
    CHANNEL_ALREADY_EXIST = "⚠ این کانال وجود دارد لطفا کانال دیگری را ارسال کنید"
    JOIN_TO_CHANNELS = "⚠ برای فعالیت در ربات باید عضو کانال های زیر بشوید"
    STAGE_ADDED = "مرحله افزوده شد"
    NOT_FOUND = "⁉ چیزی یافت نشد"
    YOU_IN_GAME = "⁉❌ شما در یک بازی هستید"
    YOU_NOT_IN_GAME = "🔴 شما اصلا در بازی نیستید"
    GROUP_GAME_CANCELED = "💢 بازی توسط ادمین/سازنده بازی, کنسل شد 💔"
    NOT_ACCESS = "❌ شما دسترسی ندارید 🚫"
    NOT_PLAYER = "👥 بازی کنی برای شروع وجود ندارد"
    NO_BALANCE = lambda price: f"⁉ شما موجودی ندارید, هزینه آن {price} بادوم است"
    
    
    # GET_PAY = f"💰 لطفا TXID تراکنش یا اسکرین شات ارسال را ارسال کنید و منتظر تایید باشید\n\n{CANCEL}"
    # WAIT_FOR_CHECK = "🔸 لطفا منتظر بمانید تا بررسی شود"
    # PAY_GETED = "📌 مدارک ارسالی شما دریافت شد منتظر پاسخ باشید"
    # PAY_NOT_GETED = "❌ مدرک دریافتی برای ادمین ارسال نشد لطفا از طریق پشتیبانی اقدام فرمایید"
    # REJECTED = "❌ رد شد"
    # PAY_REJECTED = "❌ درخواست شما توسط ادمین رد شد"
    # ACCPTED = "✅ قبول شد"
    # PAY_ACCEPTED = "✅ درخواست شما توسط ادمین قبول شد"
    # GET_PAY_AMOUNT = f"📍 لطفا مقداری رو که میخواید کاربر رو شارژ کنید وارد کنید\n\n{CANCEL}"
    # CHECK_PV = "پی ویو چک کن و مقدار رو وارد کنید عزیزمممم ❤"
    # NEED_REFERRAL = "❌ برای برداشت نیاز به 10 زیرمجموعه دارید"
    # ENTER_AMOUNT = f"📍 مقدار مبلغ را وارد کنید\n\n{CANCEL}"
    # BAD_AMOUNT = "🔸 مقدار ارسالی اشتباه است لطفا دقت کنید از موجودی خود بالاتر نباشد"
    # ENTER_WALLET = f"📜 لطفا ایدی ولت ترون خود را ارسال کنید\n\n{CANCEL}"
    # REQUEST_GETED = "✅ درخواست شما ارسال شد لطفا منتظر بمانید"
    # REQUEST_NOT_GETED = "❌ درخواست شما برای ادمین ارسال نشد لطفا این مشکل را به پشتیبانی گزارش دهید"
    # ENTER_TXID = f"💰 لطفا txid را وارد کنید : \n\n{CANCEL}"


    PLEASE_WAIT = "⏳"
    WORD_ALREADY_EXIST = "🧱 این کلمه قبلا گفته شده است"
    select_stage = lambda stage_id: f"💢 یک مرحله را انتخاب کنید \n⁉ راهنما : شما مرحله {stage_id} هستید"


    GROUP_HELP = (
        "📃 راهنمای استفاده ربات در گروه : \n\n"

        "1️⃣ - دستورات زیر برای شروع بازی جدید است :\n\n"

        f'{"\n".join(list(map(lambda x: f"`{x}`", CommandsOrText.NEW_GAME_COMMANDS_LIST)))}\n'

        "2️⃣ - دستورات زیر برای گرفتن آمار است :\n\n"

        f'{"\n".join(list(map(lambda x: f"`{x}`", CommandsOrText.GROUP_STATS)))}\n\n'

        "3️⃣ - دستورات زیر برای گرفتن راهنما است\n\n"

        f'{"\n".join(list(map(lambda x: f"`{x}`", CommandsOrText.HELP)))}\n\n'

        f"🎆 The Best Robot Game With Friends [{BotConfig.BOT_USERNAME}](https://t.me/{BotConfig.BOT_USERNAME}) ✨"
    )


    @staticmethod
    def bot_stats(users: int, channels: int, stages: int, words: int) -> str:
        return (
            f"🫂 | کاربران : {users}\n"
            f"🔐 | کانال های قفل شده : {channels}\n"
            f"🎚 | مراحل : {stages}\n"
            f"📚 | کل کلمات : {words}\n"
        )
    
    @staticmethod
    def my_account(user: User) -> str:
        return (
            f"🔢 شناسه عددی : <code>{user.user_id}</code>\n\n"
            f"🥜 بادوم های شما شما : {user.balance:,} دونه بادوم 🥜\n\n"
            f"👥 تعداد زیر مجموعه های شما : {len(user.user_referrals)}"
        )
    
    @staticmethod
    def referral_banner(user_id: int, referral_info: Configs) -> str:
        return (
            "⚠️ با دوستات بازی کن و لذت ببر\n\n"

            "میتونی هم با ربات بازی کنی و هم توی گروه با دوستات بازی کنی :)\n\n"

            f"🎁 به کاربرای جدید هم {referral_info.entry_prize:,} بادوم زمینی هدیه خوش آمدگویی میده از دستش نده 🥳👇\n\n"

            f"https://t.me/{BotConfig.BOT_USERNAME}/?start={user_id}"
        )
    
    @staticmethod
    def referral_reply(user: User, referral_info: Configs) -> str:
        return (
            f"⚠️ بنر بالا را برای دوستانتان ارسال کنید و به ازای هر شخصی که با لینک شما در ربات عضو شود {referral_info.referral_bonus:,} بادوم زمینی هدیه دریافت خواهید کرد.\n\n"

            f"👥 تعداد زیرمجموعه شما: {len(user.user_referrals)}"
        )
    
    @staticmethod
    def show_admins(admins: Iterable[User]) -> str:
        message = "👥 ادمین ها : \n\n"
        for index, admin in enumerate(admins):
            message += f"👤 <b>{index}</b> - <code>{admin.user_id}</code> \n"

        return message
    
    @staticmethod
    def message_sended(success_num: int) -> str:
        return f"👥 پیام شما با موفقیت برای {success_num} نفر ارسال شد"
    
    @staticmethod
    def channel_deleted(channel: Channel) -> str:
        return (
            "📌 کانال به مشخصات زیر به خاطر حذف ربات از ادمین ها دیلیت شد\n\n"
            f"🔸 id : {channel.channel_id}\n"
            f"🔸 title : {channel.channel_name}\n"
            f"🔸 url : {channel.channel_url}\n"
        )
    
    @staticmethod
    def referral_bonus(invited_user_id: int, amount: int) -> str:
        return (
            f"💰 کاربر عزیز شما زیر مجموعه جدید گرفتید به ایدی <code>{invited_user_id}</code> و مقدار {amount:,} بادوم به شما داده شد"
        )
    
    @staticmethod
    def deposit_request(user_id: int) -> str:
        return f"📍 کاربر با ایدی عددی {user_id} درخواست افزایش موجودی داده است\n{Strings.SELECT}"
    
    # @staticmethod
    # def send_crypto(wallet: str) -> str:
    #     return (
    #         "لطفا ابتدا مقدار مورد نیاز خود را به ادرس ولت زیر وارد کنید ✅\n"
    #         f"<code>{wallet}</code>\n"
    #         "💰 سپس لطفا TXID تراکنش یا اسکرین شات ارسال را ارسال کنید و منتظر تایید باشید"
    #     )
    
    @staticmethod
    def enter_words(last_stage: int) -> str:
        return (
            f"😁 شما درحال ساخت مرحله {last_stage} هستید\n"
            "لطفا کلمات را دانه دانه ارسال کنید و بعد از اتمام کلمات تایید را بفشارید"
        )
    

    @staticmethod
    def show_stage(stage: Stage, admin_panel: bool = False, word_sayd: list[str] | None = None, show_words: bool = True, word: str | None = None) -> str:

        if not show_words and word:
            return f"🎈 احسنت : {word}"

        letters = stage.letters
        letters = letters.split('-')
        shuffle(letters)
        letters = '-'.join(letters)
        
        words = ""
        if admin_panel:
            for i in stage.stage_words:
                words += f"**{i.word}**  \n"
        else:

            for i in stage.stage_words:
                if word_sayd and i.word in word_sayd:
                    words += "{}\n".format(i.word)
                    continue
                words += len(i.word) * " _ " + "\n"

        text = "❣ خسته نباشید \n\n" if word_sayd else f"⁉ به مرحله {stage.id} خوش آمدید\n\n"

        text += (
            
            f"🔷 حروف :   ( {letters} )\n"
            "💥 کلمات : \n"
            f"{words}"
        )

        return text


    @staticmethod
    async def game_group_started(users: Iterable[int] | None = None) -> str:

        text = "💢 بازی ساخته شد\n👥 کاربران شکرت کرده در بازی : \n"

        if users:
            for i, user in enumerate(users, 1):
                user_info = await client.get_entity(PeerUser(int(user)))
                text += f"{i} - [{user_info.first_name}](tg://user?id={user})\n"

        return text
    

    @staticmethod
    async def best_members_in_group(users: Iterable[UserInGroup]) -> str:
        
        text = f"⚡ {len(users)} نفر برتر گروه\n"

        for i, user in enumerate(users, 1):

            user_info = await client.get_entity(PeerUser(user.user.user_id))
            text += f"{i} ) [{user_info.first_name}](tg://user?id={user_info.id}) ➡ {user.point_in_group} امتیاز 🍻\n"

        text += "\n\n💥 با تلاش هیچ چیز غیر ممکن نیست"

        return text
    
    @staticmethod
    async def bests(users: Iterable[User]) -> str:

        text = f"⚡ {len(users)} نفر برتر ربات\n"

        users_info = []
        
        for user in users:

            try:
                user_info = await client.get_entity(PeerUser(user.user_id))
                point = user.balance + user.stage + user.groups_point
                mention = f"[{user_info.first_name}](https://t.me/{user_info.username})" if user_info.username else user_info.first_name
                users_info.append((point, mention))
            except:
                pass

        users_info.sort(reverse=True, key=lambda x: x[0])

        text = ""
        for i, (point, mention) in enumerate(users_info, 1):
            text += f"{i} ) {mention} ➡ {point} امتیاز 🍻\n"


        text += "\n\n💥 با تلاش هیچ چیز غیر ممکن نیست"

        return text
     