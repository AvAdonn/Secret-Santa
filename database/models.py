from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    BigInteger,
    CheckConstraint,
    DateTime,
    ForeignKey,
    Numeric,
    String,
    UniqueConstraint,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.sql import func

from database.enums import RoomStatus, UserLang, UserRole


class Base(DeclarativeBase):
    pass

class Users(Base):
    __tablename__ = 'users'
    
    tg_id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=False, unique=True)
    name: Mapped[str | None] = mapped_column(String(100))
    age: Mapped[int | None]
    description: Mapped[str | None]
    completed_profile: Mapped[bool | None]
    language: Mapped[str] = mapped_column(String, default=UserLang.RU)
    role: Mapped[str] = mapped_column(String(20), default=UserRole.USER)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

class Rooms(Base):
    __tablename__ = 'rooms'
    
    invite_code: Mapped[str] = mapped_column(String(32), primary_key=True, autoincrement=False, unique=True)
    name: Mapped[str] = mapped_column(String(100))
    creator_id: Mapped[int] = mapped_column(BigInteger, ForeignKey('users.tg_id', ondelete='CASCADE'))
    budget: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    status: Mapped[str] = mapped_column(String, default=RoomStatus.OPEN)
    exchange_at: Mapped[datetime] = mapped_column(DateTime)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=func.now())

class Participants(Base):
    __tablename__ = 'participants'
    __table_args__ = (
        UniqueConstraint("room_code", "giver_id", name="uq_room_giver"),
        CheckConstraint("giver_id != recipient_id", name="ck_not_self_gift"),
    )
    
    num_id: Mapped[int] = mapped_column(autoincrement=True, unique=True, primary_key=True)
    room_code: Mapped[str] = mapped_column(String, ForeignKey('rooms.invite_code'))
    giver_id: Mapped[int] = mapped_column(BigInteger, ForeignKey('users.tg_id'))
    recipient_id: Mapped[int | None] = mapped_column(BigInteger, ForeignKey('users.tg_id'))
    user_name: Mapped[str | None] = mapped_column(String(30))
    wishes: Mapped[str | None] = mapped_column(String)
    
        
    