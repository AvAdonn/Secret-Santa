import logging
from _collections_abc import Awaitable, Callable
from typing import Any
from fluentogram import TranslatorHub

from aiogram import BaseMiddleware
from aiogram.types import TelegramObject

from database.models import Users 

logger = logging.getLogger(__name__)

class InternationalizationMiddleware(BaseMiddleware):
    def __init__(self, hub: TranslatorHub) -> None:
        self.hub = hub
        
    async def __call__(
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: dict[str, Any]    
    ) -> Any:
        logger.info('[I18N-MD]Launch of i18n-md.')
        
        db_user: Users | None = data.get('db_user')
        locale = (db_user.language if db_user else None) or 'uk'
        
        data['i18n'] = self.hub.get_translator_by_locale(locale)
        
        return await handler(event, data)
        