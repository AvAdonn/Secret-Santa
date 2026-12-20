import asyncio
import logging
import os

from aiogram import Bot, Dispatcher
from dotenv import load_dotenv
from middleware.db_middleware import DatabaseMiddleware
from middleware.auth_middleware import AuthMiddleware
from middleware.i18n_middlewares import InternationalizationMiddleware

from database.engine import init_models
from handlers import get_routers
from services.logging import setup_logger
from services.i18n import create_translator_hub
from middleware.handler_middleware import HandlerMiddleware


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
        hub = create_translator_hub()
        dp.update.outer_middleware(InternationalizationMiddleware(hub=hub))
        
        dp.message.middleware(HandlerMiddleware())
        dp.callback_query.middleware(HandlerMiddleware())
        
        dp.startup.register(start)
        dp.include_routers(*get_routers())
        
        await bot.delete_webhook(drop_pending_updates=True)
        await dp.start_polling(bot, hub=hub)
    except Exception as e:
        logger.critical(f'[BOT]Bot crashed... | {e}', exc_info=True)
        
if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info('[BOT]Bot was stopped...')
        