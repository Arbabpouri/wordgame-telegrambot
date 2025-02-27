from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, Session, backref
from sqlalchemy import String, ForeignKey, create_engine, Integer, Text
from typing import List
from config.config import BotConfig


class Base(DeclarativeBase):
    id: Mapped[int] = mapped_column(primary_key=True)


class User(Base):
    __tablename__ = "users"
    user_id: Mapped[int] = mapped_column(unique=True)
    balance: Mapped[int] = mapped_column(default=BotConfig.DEFULT_ENTRY_PRIZE)
    stage: Mapped[int]  = mapped_column(default=1)
    groups_point: Mapped[int] = mapped_column(default=0, nullable=False, server_default="0")
    is_admin: Mapped[bool] = mapped_column(default=False)
    is_ban: Mapped[bool] = mapped_column(default=False)
    referral_active: Mapped[bool] = mapped_column(nullable=True, default=None)
    invited_by: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=True, default=None)
    referrals: Mapped[List["User"]] = relationship('User', remote_side='User.id', backref=backref('user_referrals'))
    stage_start: Mapped[List["UserStageStart"]] = relationship("UserStageStart", back_populates="user")
    start_stage_text_id : Mapped[int] = mapped_column(default=None, nullable=True)
    groups_joined: Mapped[List["UserInGroup"]] = relationship("UserInGroup", back_populates="user")
    games_created: Mapped[List["GroupGame"]] = relationship("GroupGame", back_populates="game_creator")


class Stage(Base):
    __tablename__ = "stages_table"
    letters: Mapped[str]
    stage_words: Mapped[List["Word"]] = relationship("Word", back_populates="stage")


class Word(Base):
    __tablename__ = "words_table"
    word: Mapped[str]
    stage_id: Mapped[int] = mapped_column(ForeignKey("stages_table.id"))
    stage: Mapped["Stage"] = relationship("Stage", back_populates="stage_words")


class UserStageStart(Base):
    __tablename__ = "user_stage"
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    user: Mapped["User"] = relationship("User", back_populates="stage_start")
    word_id: Mapped[int] = mapped_column(ForeignKey("words_table.id"))
    word: Mapped["Word"] = relationship("Word")
    stage_id: Mapped[int] = mapped_column(ForeignKey("stages_table.id"))
    stage: Mapped["Stage"] = relationship("Stage")
    is_sayed: Mapped[bool] = mapped_column(default=False)


class Group(Base):
    __tablename__ = "groups"
    group_id: Mapped[int] = mapped_column(unique=True)
    users: Mapped[List["UserInGroup"]] = relationship("UserInGroup", back_populates="group")
    games_started: Mapped[List["GroupGame"]] = relationship("GroupGame", back_populates="group")


class UserInGroup(Base):
    __tablename__ = "user_in_group"
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    user: Mapped["User"] = relationship("User", back_populates="groups_joined")
    group_id: Mapped[int] = mapped_column(ForeignKey("groups.id"))
    group: Mapped["Group"] = relationship("Group", back_populates="users")
    point_in_group: Mapped[int] = mapped_column(default=0)
    games: Mapped[List["UserStartGameInGroup"]] = relationship("UserStartGameInGroup", back_populates="user_in_group")


class GroupGame(Base):
    __tablename__ = "groups_game"
    game_creator_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    game_creator: Mapped["User"] = relationship("User", back_populates="games_created")
    group_id: Mapped[int] = mapped_column(ForeignKey("groups.id", ondelete="CASCADE"))
    group: Mapped["Group"] = relationship("Group", back_populates="games_started")
    stage_id: Mapped[int] = mapped_column(ForeignKey("stages_table.id", ondelete="CASCADE"))
    stage: Mapped["Stage"] = relationship("Stage")
    users_in_game: Mapped[List["UserStartGameInGroup"]] = relationship("UserStartGameInGroup", back_populates="group_game")
    game_started: Mapped[bool] = mapped_column(default=False)
    words_sayd: Mapped[List["WordSaydGroupGame"]] = relationship("WordSaydGroupGame", back_populates="game")
    stage_status_message_id: Mapped[int]


class UserStartGameInGroup(Base):
    __tablename__ = "group_user_game"
    user_in_group_id: Mapped[int] = mapped_column(ForeignKey("user_in_group.id", ondelete="CASCADE"))
    user_in_group: Mapped["UserInGroup"] = relationship("UserInGroup", back_populates="games")
    group_game_id: Mapped[int] = mapped_column(ForeignKey("groups_game.id", ondelete="CASCADE"))
    group_game: Mapped["GroupGame"] = relationship("GroupGame", back_populates="users_in_game")


class WordSaydGroupGame(Base):
    __tablename__ = "word_sayd_group_game"
    game_id: Mapped[int] = mapped_column(ForeignKey("groups_game.id"))
    game: Mapped["GroupGame"] = relationship("GroupGame", back_populates="words_sayd")
    word_id: Mapped[int] = mapped_column(ForeignKey("words_table.id"))
    word: Mapped["Word"] = relationship("Word")
    is_sayed: Mapped[bool] = mapped_column(default=False)


class Channel(Base):
    __tablename__ = "channels"
    channel_id: Mapped[int] = mapped_column(unique=True)
    channel_name: Mapped[str] = mapped_column(String(300))
    channel_url: Mapped[str] = mapped_column(String(350))


class Configs(Base):
    __tablename__ = "configs"
    trust_channel_url: Mapped[str] = mapped_column(String(300), default=BotConfig.DEFULT_TRUST_CHANNEL_URL)
    trust_text: Mapped[str] = mapped_column(Text(BotConfig.TEXT_LONG), default=BotConfig.DEFULT_HELP_TEXT)
    rules_text: Mapped[str] = mapped_column(Text(BotConfig.TEXT_LONG), default=BotConfig.DEFULT_RULES_TEXT)
    entry_prize: Mapped[int] = mapped_column(Integer, default=BotConfig.DEFULT_ENTRY_PRIZE)
    referral_bonus: Mapped[int] = mapped_column(Integer, default=BotConfig.DEFULT_REFERRAL_BONUS)


engine = create_engine("sqlite:///database.db", echo=False, pool_size=60, max_overflow=35, pool_timeout=120.0, connect_args={'check_same_thread': False})


def clear_data() -> None:
    with Session(engine) as session:
        games = session.query(GroupGame).all()
        for game in games:
            for user in game.users_in_game:
                session.delete(user)
            for word in game.words_sayd:
                session.delete(word)
            session.delete(game)
        session.commit()


def create_table() -> None:
    Base.metadata.create_all(bind=engine)


def default_data() -> None:

    with Session(bind=engine) as session:

        for admin in BotConfig.DEFULT_ADMINS_USER_ID:
            get_admin = session.query(User).filter_by(user_id=admin).first()
            if not get_admin:
                session.add(User(user_id=admin, is_admin=True))
            elif not get_admin.is_admin:
                get_admin.is_admin = True
        
        configs = session.query(Configs).first()

        if not configs:

            configs = Configs()
            session.add(configs)

        session.commit()
