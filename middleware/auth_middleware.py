from aiogram import BaseMiddleware
from aiogram.types import TelegramObject, Message, CallbackQuery, User
import logging
from typing import Any, Callable, Awaitable

from database.engine import async_session

from database.requests import get_user, create_user

logger = logging.getLogger(__name__)

class AuthMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: dict[str, Any]
    ) -> Any:
        logger.info('[AUTH-MD]Launch of md.')
                    
        user: User | None = data.get('event_from_user')
            
        if user is None:
            logger.info('[DB-MD]A non-user was caught.')
            return
            
        if user.is_bot:
            return await handler(event, data)
            
        db_user = await get_user(data['session'], user.id)
        if db_user is None:
            db_user = await create_user(data['session'], user.id, user.first_name)
            
        data['db_user'] = db_user
            
        return await handler(event, data)
        