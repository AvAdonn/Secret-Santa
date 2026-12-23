import logging
import os

from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from .models import Base

logger = logging.getLogger(__name__)
load_dotenv()

db_url = os.getenv('DB_URL')
if db_url is None:
    logger.error('[DB-URL]The url missing...')
    raise ValueError

engine = create_async_engine(
    db_url,
    echo=False
)

async_session = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)

async def init_models():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
        logger.info('[ENGINE]The database was successfully created.')