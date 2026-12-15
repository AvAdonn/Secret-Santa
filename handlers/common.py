from aiogram import Router
import logging
from aiogram.filters import Command
from aiogram.types import Message

logger = logging.getLogger(__name__)
common = Router(name='common')

@common.message(Command('start'))
async def cmd_start(message: Message):
    await message.answer('Hello! I`m your Secret Santa')
    
    