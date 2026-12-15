import asyncio
import logging
import os

from aiogram import Bot, Dispatcher
from dotenv import load_dotenv
from middleware.db_middleware import DatabaseMiddleware
from middleware.auth_middleware import AuthMiddleware

from database.engine import init_models
from handlers import get_routers
from services.logging import setup_logger


load_dotenv()
setup_logger()
logger = logging.getLogger(__name__)

async def start():
    await init_models()
    logger.info('[BOT]The bot was launched.')

async def main():
    token = os.getenv('TOKEN')
    if token is None:
        logger.error('[TOKEN-ERROR]Token missing...')
        raise ValueError()
    
    bot = Bot(token)
    dp = Dispatcher()
    
    try:
        dp.update.outer_middleware(DatabaseMiddleware())
        dp.update.outer_middleware(AuthMiddleware())
                
        dp.startup.register(start)
        dp.include_routers(*get_routers())
        
        await bot.delete_webhook(drop_pending_updates=True)
        await dp.start_polling(bot)
    except Exception as e:
        logger.critical(f'[BOT]Bot crashed... | {e}', exc_info=True)
        
if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info('[BOT]Bot was stopped...')
        