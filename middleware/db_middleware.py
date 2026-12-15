from aiogram import BaseMiddleware
from aiogram.types import TelegramObject, Message, CallbackQuery
import logging
from typing import Any, Callable, Awaitable

from database.engine import async_session

logger = logging.getLogger(__name__)

class DatabaseMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: dict[str, Any]
    ) -> Any:
        logger.info('[DB-MD]Launch of DB-MD.')
        async with async_session() as session:
            data['session'] = session
            return await handler(event, data)
        