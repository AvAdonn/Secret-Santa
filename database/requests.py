from sqlalchemy.ext.asyncio import AsyncSession
from database.models import Users

from database.enums import UserRole
from sqlalchemy import select 
from sqlalchemy.exc import IntegrityError
import logging

logger = logging.getLogger(__name__)

async def get_user(session: AsyncSession, tg_id: int) -> Users | None:
    return await session.scalar(select(Users).where(Users.tg_id == tg_id))

async def create_user(session: AsyncSession, tg_id: int, name: str | None) -> Users | None:
    session.add(Users(
        tg_id=tg_id,
        name=name,
        role=UserRole.USER
    ))
    try: 
        await session.commit()
        logger.info('[REQ]The user has been added to the database')
        return await get_user(session, tg_id)
    
    except IntegrityError:
        logger.error('[REQ]The user was not created.')
        await session.rollback()
        return await get_user(session, tg_id)
    