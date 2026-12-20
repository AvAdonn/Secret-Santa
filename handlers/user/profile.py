from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.exceptions import TelegramBadRequest
import database.requests as req
from database.models import Users

from aiogram.fsm.context import FSMContext

from fluentogram import TranslatorRunner
from aiogram import Bot

import keyboards.inline as inl

from helpers.images import photos
from states.profile import ProfileState

from sqlalchemy.ext.asyncio import AsyncSession

import logging

profile = Router(name='profile')
logger = logging.getLogger(__name__)


async def all_messages(state: FSMContext, message_id: int) -> None:
    data = await state.get_data()
    
    all_messages: list[int] = data.get('all_messages', [])
    
    all_messages.append(message_id)
    await state.update_data(all_messages=all_messages)

async def all_clean(state: FSMContext, bot: Bot, chat_id: int) -> None:
    data = await state.get_data()
    all_messages = data.get('all_messages', [])
    
    for el in all_messages:
        try:
            await bot.delete_message(chat_id, el)
        except TelegramBadRequest as e:
            logger.info(f'[CLEANER]Clean error -> {e}')
    
    await state.update_data(all_messages = [])


@profile.message(F.text == 'Мій Санта-профіль')
async def msg_profile(message: Message, db_user: Users, i18n: TranslatorRunner, state: FSMContext):
    await state.set_state(None)
    try:
        await message.delete()
    except TelegramBadRequest:
        logger.error('[PROFILE]Can`t delete the message.')
    if db_user.completed_profile:
        await message.answer_photo(
            photo=photos['profile'],
            caption=i18n.get(
            'profile-completed',
            user_id=db_user.tg_id,
            name=db_user.name,
            age=db_user.age,
            description=db_user.description,
            reg_date=db_user.created_at
                ),
            reply_markup=inl.profile(i18n),
            parse_mode='HTML'
            )
        return
    
    profile_msg = await message.answer_photo(
        photo=photos['profile'],
        caption=i18n.get('not-profile-completed'),
        parse_mode='HTML'
    )
    ask_message = await message.answer(i18n.get('first-step'), reply_markup=inl.cancel(i18n), parse_mode='HTML')
    
    await state.set_state(ProfileState.profile_name)
    await state.update_data(profile_msg=profile_msg.message_id)
        
    await all_messages(state, ask_message.message_id)
    
@profile.message(ProfileState.profile_name)
async def fsm_name(message: Message, state: FSMContext, i18n: TranslatorRunner, bot: Bot):
    text = (message.text or '').strip()
    try:
        await message.delete()
    except TelegramBadRequest:
        logger.error('[SET-NAME]Delete error.')
    
    if not text or len(text) <= 3 or len(text) > 100:
        await all_clean(state, bot, message.chat.id)
        warn_message = await message.answer(i18n.get('warning-message'), reply_markup=inl.cancel(i18n), parse_mode='HTML')
        await all_messages(state, warn_message.message_id)
        return
    
    await state.update_data(name=text)
    await all_clean(state, bot, message.chat.id)
    age_message = await message.answer(i18n.get('age-profile'), reply_markup=inl.cancel(i18n), parse_mode='HTML')
    await all_messages(state, age_message.message_id)
    
    await state.set_state(ProfileState.profile_age)
    

@profile.message(ProfileState.profile_age)
async def fsm_age(message: Message, state: FSMContext, i18n: TranslatorRunner, bot: Bot):
    age = (message.text or '').strip()
    
    try:
        await message.delete()
    except TelegramBadRequest:
        logger.error('[SET-AGE]Delete error.')
    
    if not age.isdigit() or not (1 <= int(age) <= 1488):
        await all_clean(state, bot, message.chat.id)
        warn_message = await message.answer(i18n.get('warning-message'), reply_markup=inl.cancel(i18n), parse_mode='HTML')
        await all_messages(state, warn_message.message_id)
        return
    
    await state.update_data(age=int(age))
    await all_clean(state, bot, message.chat.id)
    age_message = await message.answer(i18n.get('description-profile'), reply_markup=inl.cancel(i18n), parse_mode='HTML')
    await all_messages(state, age_message.message_id)
    
    await state.set_state(ProfileState.profile_description)
    

@profile.message(ProfileState.profile_description)
async def fsm_description(message: Message, session: AsyncSession, state: FSMContext, i18n: TranslatorRunner, bot: Bot, db_user: Users):
    text = (message.text or '').strip()
    
    try:
        await message.delete()
    except TelegramBadRequest:
        logger.error('[SET-DESC]Delete error.')
    
    if not text or not (10 <= len(text)):
        await all_clean(state, bot, message.chat.id)
        warn_message = await message.answer(i18n.get('warning-message'), reply_markup=inl.cancel(i18n), parse_mode='HTML')
        await all_messages(state, warn_message.message_id)
        return
    
    data = await state.get_data()
    name = data.get('name')
    age = data.get('age')
    
    if name and age:
        success = await req.add_user_info(session, db_user, name,  age, text)
        if not success:
            await message.answer(i18n.get('profile-not-saved'), parse_mode='HTML')
            await state.clear()
            await all_clean(state, bot, message.chat.id)
            return
        
        msg = data['profile_msg']
        
        await all_messages(state, msg)
        await message.answer_photo(
                    photo=photos['profile'],
                    caption=i18n.get(
                    'profile-completed',
                    user_id=db_user.tg_id,
                    name=db_user.name,
                    age=db_user.age,
                    description=db_user.description,
                    reg_date=db_user.created_at
                    ), reply_markup=inl.profile(i18n), parse_mode='HTML')
        
    
    await all_clean(state, bot, message.chat.id)
    await state.clear()
    
