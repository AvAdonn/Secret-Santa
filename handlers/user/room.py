import logging

from aiogram import F, Router
from aiogram.exceptions import TelegramBadRequest
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery, InputMediaPhoto
from fluentogram import TranslatorRunner
from database.models import Users
from sqlalchemy.ext.asyncio import AsyncSession
import keyboards.inline as inl

from helpers.images import photos

room = Router(name='room')
logger = logging.getLogger(__name__)


@room.message(F.text == 'Новорічні кімнати')
async def msg_rooms(message: Message, state: FSMContext, i18n: TranslatorRunner):
    await state.clear()
    
    try:
        await message.delete()
    except TelegramBadRequest as e:
        logger.debug(f'[ROOM]Can`t delete the message -> {e}')
    
    text = i18n.get('main-rooms')
    
    await message.answer_photo(
        photo=photos['rooms'],
        caption=text,
        parse_mode='HTML',
        reply_markup=inl.rooms(i18n)
    )


@room.callback_query(F.data == 'room:my')
async def clb_room_create(callback: CallbackQuery, i18n: TranslatorRunner, session: AsyncSession, db_user: Users):
    media = InputMediaPhoto(
        media=photos['my_rooms'],
        caption=i18n.get('clb-my-rooms')
    )
    
    if isinstance(callback.message, Message):
        await callback.message.edit_media(
            media=media,
            parse_mode='HTML',
            reply_markup=await inl.my_rooms(session, db_user.tg_id, i18n)
        )

