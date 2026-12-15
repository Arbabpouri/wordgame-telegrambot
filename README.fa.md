🌐 [English](README.md) · **فارسی**

# ربات تلگرام بازی کلمات بادوم‌زمینی (BadumZamini WordGame)

یک ربات بازی حدس کلمه به زبان فارسی برای تلگرام، ساخته شده با **Telethon** و **SQLAlchemy** که هم از بازی تک‌نفره مرحله‌ای در پیوی ربات و هم از بازی چندنفره در گروه‌های تلگرامی پشتیبانی می‌کند.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Telethon](https://img.shields.io/badge/Telethon-1.36.0-26A5E4?logo=telegram&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0.32-D71F00)

## امکانات

- **بازی تک‌نفره (پیوی ربات):** عبور از مراحل مختلف با حدس کلمات از روی حروف نمایش‌داده‌شده، دریافت موجودی («بادوم») و استفاده از راهنمایی کلمه با پرداخت موجودی.
- **بازی چندنفره در گروه:** ایجاد لابی بازی در گروه‌های تلگرامی، عضویت یا خروج بازیکنان با دکمه‌های شیشه‌ای، رقابت برای حدس کلمات و کسب امتیاز گروهی.
- **نفرات برتر و آمار:** مشاهده برترین بازیکنان در کل ربات و در هر گروه (`/stats`).
- **سیستم زیرمجموعه‌گیری:** دعوت از دوستان با لینک اختصاصی (`/start <user_id>`) همراه با بنر دعوت (`bot/images/referral.png`) و پاداش قابل تنظیم.
- **قفل عضویت در کانال‌ها:** الزام کاربران به عضویت در کانال‌های اسپانسر پیش از استفاده از ربات.
- **پنل مدیریت (`/admin` یا `/panel`):**
  - مشاهده آمار ربات (تعداد کاربران، کانال‌ها، مراحل و کلمات)
  - افزودن، مشاهده و ویرایش مراحل و کلمات
  - افزودن، حذف و مشاهده لیست ادمین‌ها
  - بن/آن‌بن کردن کاربران و مشاهده مشخصات کاربر
  - مدیریت کانال‌های اسپانسر
  - ارسال پیام همگانی به همه کاربران یا پیام به یک کاربر خاص
  - تغییر متن قوانین، متن آموزش، هدیه استارت، هزینه زیرمجموعه و لینک کانال پشتیبانی

## تکنولوژی‌های استفاده‌شده

- **زبان:** Python 3.10+
- **کتابخانه تلگرام:** [Telethon](https://docs.telethon.dev/) `1.36.0`
- **پایگاه داده و ORM:** SQLite + [SQLAlchemy](https://www.sqlalchemy.org/) `2.0.32`
- **مهاجرت دیتابیس:** Alembic (`bot/alembic.ini`, `bot/migrations/`)
- **اعتبارسنجی:** Pydantic `2.8.2`

## ساختار پروژه

```text
wordgame-telegrambot/
├── README.md
├── README.fa.md
├── requirements.txt
└── bot/
    ├── alembic.ini
    ├── main.py                  # نقطه شروع، ساخت دیتابیس و ثبت هندلرها
    ├── config/
    │   ├── config.py            # تنظیمات BotConfig (اطلاعات API، مقادیر پیش‌فرض و متون)
    │   └── strings.py           # پیام‌ها و متون فارسی ربات
    ├── images/
    │   └── referral.png         # تصویر بنر زیرمجموعه‌گیری
    ├── migrations/              # تنظیمات مهاجرت Alembic
    └── modules/
        ├── enums.py             # کلاس StageLevel (ESAY, MEDIUM, HARD)
        ├── database/
        │   └── database.py      # مدل‌های SQLAlchemy و توابع دیتابیس
        └── handlers/
            ├── app.py           # راه‌اندازی کلاینت Telethon
            ├── buttons.py       # ساخت دکمه‌های متنی و شیشه‌ای
            ├── group_handlers.py# هندلرهای بازی و آمار گروه
            ├── pv_handlers.py   # هندلرهای پیوی کاربر و پنل ادمین
            ├── rules.py         # فیلترهای رویدادها
            ├── step.py          # مدیریت وضعیت مراحل ورودی کاربر
            └── utils.py         # بررسی عضویت کانال، ارسال همگانی و توابع کمکی
```

## راه‌اندازی و نصب

### پیش‌نیازها

- پایتون نسخه 3.10 یا بالاتر
- دریافت `API_ID` و `API_HASH` از [my.telegram.org](https://my.telegram.org)
- دریافت توکن ربات از [@BotFather](https://t.me/BotFather)

### مراحل نصب

1. کلون کردن مخزن:
   ```bash
   git clone https://github.com/Arbabpouri/wordgame-telegrambot.git
   cd wordgame-telegrambot
   ```

2. ساخت و فعال‌سازی محیط مجازی:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. نصب پیش‌نیازها:
   ```bash
   pip install -r requirements.txt
   ```

## پیکربندی

تمامی تنظیمات در کلاس `BotConfig` داخل فایل [`bot/config/config.py`](bot/config/config.py) قرار دارند. پیش از اجرای ربات مقادیر زیر را ویرایش کنید:

| کلید | توضیح | مقدار پیش‌فرض / نمونه |
| :--- | :--- | :--- |
| `SESSION_NAME` | نام فایل سشن Telethon | `"BadumZamini"` |
| `API_ID` | شناسه API تلگرام | `123` |
| `API_HASH` | هش API تلگرام | `"123"` |
| `BOT_TOKEN` | توکن ربات تلگرام | `"123"` |
| `BOT_USERNAME` | نام کاربری ربات بدون `@` | `"BadomZamini_RoBot"` |
| `DEFULT_ADMINS_USER_ID` | مجموعه آیدی عددی ادمین‌های پیش‌فرض | `{2056493966, 1672680335}` |
| `CREATOR_USER_ID` | آیدی عددی سازنده ربات | `2056493966` |
| `SUPPORT_USERNAME` | نام کاربری پشتیبانی بدون `@` | `"Jarrare"` |
| `REFERRAL_IMAGE_ADDRESS` | مسیر تصویر زیرمجموعه‌گیری (نسبت به `bot/`) | `"./images/referral.png"` |
| `DEFULT_TRUST_CHANNEL_URL` | آدرس پیش‌فرض کانال پشتیبانی/اعتماد | `"t.me/MohammadMahdiArbabpouri"` |
| `DEFAULT_HELP_WORD_STRING_PRICE` | هزینه راهنمایی کلمه | `3` |
| `DEFULT_ENTRY_PRIZE` | موجودی اولیه کاربر جدید | `5` |
| `DEFULT_REFERRAL_BONUS` | پاداش هر زیرمجموعه | `3` |
| `PAGINATION` / `PAGINATION_LIMIT_LINE` | تنظیمات صفحه‌بندی لیست مراحل | `20` / `5` |

## نحوه اجرا و استفاده

ربات را از داخل پوشه `bot/` اجرا کنید تا مسیرهای نسبی (`database.db`، `./images/referral.png` و ایمپورت ماژول‌ها) به درستی کار کنند:

```bash
cd bot
python main.py
```

در اولین اجرا، تابع `check_db()` فایل `database.db` را می‌سازد، ادمین‌ها و تنظیمات پیش‌فرض را اضافه می‌کند و در اجراهای بعدی بازی‌های گروهی ناتمام قبلی را پاک‌سازی می‌کند.

### دستورات ربات

**در پیوی ربات:**
- `/start` (یا `/start <user_id>`) — نمایش منوی اصلی (و ثبت معرف در صورت ورود با لینک دعوت)
- `/admin` یا `/panel` — ورود به پنل ادمین (مخصوص ادمین‌ها)
- `/cancel` — لغو عملیات در حال انجام

**در گروه:**
- `/start_game`، `/start`، `شروع بازی` — شروع بازی جدید در گروه
- `/stats`، `آمار`، `امار`، `نفرات برتر`، `برتر` — نمایش نفرات برتر گروه
- `/help`، `help`، `commands`، `راهنما`، `دستورات`، `کمک` — نمایش راهنمای استفاده در گروه
