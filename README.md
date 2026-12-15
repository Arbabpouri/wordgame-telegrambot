🌐 **English** · [فارسی](README.fa.md)

# BadumZamini WordGame

A Persian-language Telegram word puzzle bot built with **Telethon** and **SQLAlchemy**, supporting both solo stage-based gameplay in private chat and multiplayer word games in Telegram groups.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Telethon](https://img.shields.io/badge/Telethon-1.36.0-26A5E4?logo=telegram&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0.32-D71F00)

## Features

- **Solo Mode (Private Chat):** Progress through word stages by guessing valid words from given letters, earn in-game balance ("Badum" / peanuts), and spend balance for word hints.
- **Multiplayer Group Mode:** Create game lobbies in Telegram groups, let members join/leave via inline buttons, compete to guess stage words, and earn group points.
- **Leaderboards & Stats:** View top players globally and per-group (`/stats`).
- **Referral System:** Invite friends via personal referral links (`/start <user_id>`) with a referral banner (`bot/images/referral.png`) and configurable referral bonuses.
- **Forced Channel Subscription:** Require users to join configured sponsor channels before accessing bot features.
- **Admin Panel (`/admin` or `/panel`):**
  - View bot statistics (users, channels, stages, words)
  - Add, view, and edit stages and words
  - Add, remove, and list bot admins
  - Ban/unban users and inspect user profiles
  - Manage sponsor channels
  - Broadcast messages to all users or a single user
  - Update rules text, help text, entry prize, referral bonus, and trust channel URL at runtime

## Tech Stack

- **Language:** Python 3.10+
- **Telegram Framework:** [Telethon](https://docs.telethon.dev/) `1.36.0`
- **Database & ORM:** SQLite + [SQLAlchemy](https://www.sqlalchemy.org/) `2.0.32`
- **Migrations:** Alembic (`bot/alembic.ini`, `bot/migrations/`)
- **Validation:** Pydantic `2.8.2`

## Project Structure

```text
wordgame-telegrambot/
├── README.md
├── README.fa.md
├── requirements.txt
└── bot/
    ├── alembic.ini
    ├── main.py                  # Entry point, DB initialization, and event handlers
    ├── config/
    │   ├── config.py            # BotConfig settings (API credentials, defaults, texts)
    │   └── strings.py           # Persian UI messages and dynamic formatters
    ├── images/
    │   └── referral.png         # Referral banner image
    ├── migrations/              # Alembic migration environment
    └── modules/
        ├── enums.py             # StageLevel enum (ESAY, MEDIUM, HARD)
        ├── database/
        │   └── database.py      # SQLAlchemy models and DB helpers
        └── handlers/
            ├── app.py           # Telethon client initialization
            ├── buttons.py       # Reply and inline keyboard builders
            ├── group_handlers.py# Group game & stats handlers
            ├── pv_handlers.py   # Private chat user & admin handlers
            ├── rules.py         # Event filter rules
            ├── step.py          # Conversation step state management
            └── utils.py         # Channel join checks, broadcasting, helpers
```

## Getting Started

### Prerequisites

- Python 3.10 or higher
- A Telegram `API_ID` and `API_HASH` from [my.telegram.org](https://my.telegram.org)
- A Telegram Bot Token from [@BotFather](https://t.me/BotFather)

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Arbabpouri/wordgame-telegrambot.git
   cd wordgame-telegrambot
   ```

2. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

All configuration values are defined in `BotConfig` inside [`bot/config/config.py`](bot/config/config.py). Update the following fields before running the bot:

| Key | Description | Default / Example |
| :--- | :--- | :--- |
| `SESSION_NAME` | Telethon session file name | `"BadumZamini"` |
| `API_ID` | Telegram API ID | `123` |
| `API_HASH` | Telegram API Hash | `"123"` |
| `BOT_TOKEN` | Telegram Bot Token | `"123"` |
| `BOT_USERNAME` | Bot username without `@` | `"BadomZamini_RoBot"` |
| `DEFULT_ADMINS_USER_ID` | Set of default admin Telegram user IDs | `{2056493966, 1672680335}` |
| `CREATOR_USER_ID` | Bot creator Telegram user ID | `2056493966` |
| `SUPPORT_USERNAME` | Support Telegram username without `@` | `"Jarrare"` |
| `REFERRAL_IMAGE_ADDRESS` | Path to referral banner image (relative to `bot/`) | `"./images/referral.png"` |
| `DEFULT_TRUST_CHANNEL_URL` | Default trust/support channel URL | `"t.me/MohammadMahdiArbabpouri"` |
| `DEFAULT_HELP_WORD_STRING_PRICE` | Hint cost in private/group games | `3` |
| `DEFULT_ENTRY_PRIZE` | Initial balance for new users | `5` |
| `DEFULT_REFERRAL_BONUS` | Bonus awarded per valid referral | `3` |
| `PAGINATION` / `PAGINATION_LIMIT_LINE` | Stage list pagination settings | `20` / `5` |

## Usage

Run the bot from inside the `bot/` directory so relative paths (`database.db`, `./images/referral.png`, and module imports) resolve correctly:

```bash
cd bot
python main.py
```

On first launch, `check_db()` automatically creates `database.db`, populates default admins and `Configs`, and clears any stale group games on restart.

### Commands

**Private Chat:**
- `/start` (or `/start <user_id>`) — Open the main menu (and register referral if invited)
- `/admin` or `/panel` — Open the admin panel (admins only)
- `/cancel` — Cancel the current multi-step input operation

**Group Chat:**
- `/start_game`, `/start`, `شروع بازی` — Start a new group word game lobby
- `/stats`, `آمار`, `امار`, `نفرات برتر`, `برتر` — Show group top players
- `/help`, `help`, `commands`, `راهنما`, `دستورات`, `کمک` — Show group usage guide
