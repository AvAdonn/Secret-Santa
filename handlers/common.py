import logging

from aiogram import Bot, F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, InputMediaPhoto, Message
from fluentogram import TranslatorRunner

import keyboards.reply as kb
from handlers.user.profile import all_clean
from helpers.images import photos

logger = logging.getLogger(__name__)
common = Router(name='common')

@common.message(Command('start'))
async def cmd_start(message: Message, i18n: TranslatorRunner):
    await message.answer_photo(
        photo=photos['main'],
        caption=i18n.get('main'), 
        reply_markup=kb.main_kb(i18n), 
        parse_mode='HTML'
    )


@common.callback_query(F.data == 'back:main')
async def clb_back_main(callback: CallbackQuery, i18n: TranslatorRunner, state: FSMContext, bot: Bot):
    await state.clear()
    if isinstance(callback.message, Message):
        await all_clean(state, bot, callback.message.chat.id)
        
    media = InputMediaPhoto(
        media=photos['main'],
        caption=i18n.get('main'),
        parse_mode='HTML',
    )
    if isinstance(callback.message, Message):
        await callback.message.edit_media(media=media)
    
    await callback.answer()
    

@common.message(F.photo)
async def take_photo(message: Message):
    photo_id = message.photo[-1].file_id if message.photo else None
    await message.reply(f'<code>{photo_id}</code>', parse_mode='HTML')
    
    
@common.message(F.entities)
async def take_emoji(message: Message):
    emoji_id = message.entities[0].custom_emoji_id if message.entities else None
    await message.reply(f'<code>{emoji_id}</code>', parse_mode='HTML')