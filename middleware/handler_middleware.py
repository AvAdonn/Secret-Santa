import logging
from collections.abc import Awaitable, Callable
from typing import Any

from aiogram import BaseMiddleware
from aiogram.types import TelegramObject

from database.engine import async_session

logger = logging.getLogger(__name__)


class HandlerMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: dict[str, Any]    
    ) -> Any: 
        handler_obj = data.get('handler')
        
        if handler_obj is not None:
            handler_name = handler_obj.callback.__name__
            handler_module = handler_obj.callback.__module__
            logger.info(f'[HANDLER] {handler_module}.{handler_name} ')
        else:
            logger.info('[HANDLER]Handler not found.')
            
        return await handler(event, data)