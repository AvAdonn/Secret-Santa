import logging

from aiogram import F, Router
from aiogram.exceptions import TelegramBadRequest
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, InputMediaPhoto, Message
from fluentogram import TranslatorHub, TranslatorRunner
from sqlalchemy.ext.asyncio import AsyncSession

import database.requests as req
import keyboards.inline as inl
from callbacks.language import LanguageCallback
from database.models import Users
from helpers.images import photos

logger = logging.getLogger(__name__)

settings = Router(name='settings')

async def main_settings(event: Message | CallbackQuery, i18n: TranslatorRunner):
    if isinstance(event, Message):
        try:
            await event.delete()
        except TelegramBadRequest:
            pass
        
        await event.answer_photo(
            photo=photos['settings'],
            caption=i18n.get('settings'), 
            reply_markup=inl.settings(i18n),
            parse_mode='HTML'
        )
        return
    
    if isinstance(event.message, Message):
        media = InputMediaPhoto(
            media=photos['settings'],
            caption=i18n.get('settings'), 
            reply_markup=inl.settings(i18n),
            parse_mode='HTML'
        )
        try:
            await event.message.edit_media(media=media, reply_markup=inl.settings(i18n))
        except TelegramBadRequest:
            logger.error('[SET]Menu error rendering.')
        
    await event.answer()


@settings.message(F.text == 'Параметри')
async def mes_setting(message: Message, i18n: TranslatorRunner, state: FSMContext):
    await state.set_state(None)
    await main_settings(message, i18n)
    
    
@settings.callback_query(F.data == 'set:language')
async def clb_set_language(callback: CallbackQuery, db_user: Users, i18n: TranslatorRunner):
    current_language = db_user.language
    
    media = InputMediaPhoto(
        media=photos['language'],
        caption=i18n.get('set-language'),
        parse_mode='HTML',
    )
    try:
        if isinstance(callback.message, Message):
            await callback.message.edit_media(media=media, reply_markup=inl.language(i18n, current_language), parse_mode='HTML')
    except TelegramBadRequest as e:
        logger.warning(f'[SET]Image change error -> {e} ')
    
    await callback.answer()
    

@settings.callback_query(LanguageCallback.filter())
async def clb_change_lang(
    callback: CallbackQuery, 
    i18n: TranslatorRunner, 
    hub: TranslatorHub, 
    session: AsyncSession,
    db_user: Users,
    callback_data: LanguageCallback
):
    code = callback_data.code
    
    if code == db_user.language:
        await callback.answer(
            text=i18n.get('your-lang')
        )
        return
    
    success = await req.change_language(session, db_user, code)
    
    if not success:
        await callback.answer(text=i18n.get('not-changed'), parse_mode='HTML')
        return
    
    new_i18n = hub.get_translator_by_locale(code)
    
    await callback.answer(text=new_i18n.get('changed-language'), parse_mode='HTML')
    
    try:
        if isinstance(callback.message, Message):
            await callback.message.edit_caption(
                caption=new_i18n.get('set-language'),
                parse_mode='HTML',
                reply_markup=inl.language(new_i18n, code)
            )
    except TelegramBadRequest as e:
        logger.warning(f'[SET]Some error -> {e}', exc_info=True)
        
    await callback.answer()    
        
        
@settings.callback_query(F.data == 'main:settings')
async def clb_back_settings(callback: CallbackQuery, i18n: TranslatorRunner):
    await main_settings(callback, i18n)


@settings.callback_query(F.data == 'set:support')
async def clb_support(callback: CallbackQuery, i18n: TranslatorRunner):
    media = InputMediaPhoto(
        media=photos['support'],
        caption=i18n.get('set-support'),
        parse_mode='HTML'
    )
    
    if isinstance(callback.message, Message):
        await callback.message.edit_media(media=media, reply_markup=inl.support(i18n), parse_mode='HTML')
    
    await callback.answer()
    
    