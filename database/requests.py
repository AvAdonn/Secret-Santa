import logging

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from database.enums import UserRole
from database.models import Users, Rooms, Participants

logger = logging.getLogger(__name__)

async def get_user(session: AsyncSession, tg_id: int) -> Users | None:
    return await session.scalar(select(Users).where(Users.tg_id == tg_id))

async def create_user(session: AsyncSession, tg_id: int, name: str | None, language: str | None) -> Users | None:
    session.add(Users(
        tg_id=tg_id,
        name=name,
        role=UserRole.USER,
        language=language
    ))
    try: 
        await session.commit()
        logger.info('[REQ]The user has been added to the database')
        return await get_user(session, tg_id)
    
    except IntegrityError:
        logger.error('[REQ]The user was not created.')
        await session.rollback()
        return await get_user(session, tg_id)
    
async def change_language(session: AsyncSession, db_user: Users, code: str) -> bool:
    try:
        db_user.language = code
        await session.merge(db_user)
        await session.commit()
        logger.info('[REQ]Language changed.')
        
        return True
    except Exception:
        logger.warning('[REQ]Lang not changed.')
        await session.rollback()
        return False
    

async def add_user_info(session: AsyncSession, db_user: Users, name: str, age: int, description: str) -> bool:
    db_user.name = name
    db_user.age = age
    db_user.description = description
    db_user.completed_profile = True
    
    try:
        await session.commit()
        return True
    except SQLAlchemyError as e:
        await session.rollback()
        logger.error(f'[ADD-INFO]Failed to update user-info -> {e}')
        return False


async def get_rooms(session: AsyncSession, tg_id: int) -> list[tuple[str, str]]:
    res = await session.execute(
        select(Rooms.invite_code, Rooms.name)
        .join(Participants, Participants.room_code == Rooms.invite_code)
        .where(Participants.giver_id == tg_id))

    return list(res.tuples().all()) 
