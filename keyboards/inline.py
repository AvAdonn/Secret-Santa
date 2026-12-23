from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)
from aiogram.utils.keyboard import InlineKeyboardBuilder
from fluentogram import TranslatorRunner

import database.requests as req

from callbacks.language import LanguageCallback 
from callbacks.rooms import MyRoomsCallback
from helpers.available_laguages import languages
from database.models import Users

from sqlalchemy.ext.asyncio import AsyncSession


def settings(i18n: TranslatorRunner) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(
                text=i18n.get('inl-language'),
                callback_data='set:language',
                icon_custom_emoji_id='5974475701179387553',
                style='primary'
            ),
            InlineKeyboardButton(
                text=i18n.get('inl-support'),
                callback_data='set:support',
                icon_custom_emoji_id='5974079846928616863',
                style='primary'
            )],
            [InlineKeyboardButton(
                text=i18n.get('inl-back'),
                callback_data='back:main',
                icon_custom_emoji_id='5792075045777982316')]
        ]
    )
    
def language(i18n: TranslatorRunner, current_lang: str) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    
    for code, (text, emoji) in languages.items():
        text = f'•{text}' if code == current_lang else text
        builder.button(
            text=text,
            callback_data=LanguageCallback(code=code).pack(),
            icon_custom_emoji_id=emoji,
            style='danger'
        )
        
    builder.button(
        text=i18n.get('inl-back'),
        callback_data='main:settings',
        icon_custom_emoji_id='5792075045777982316'
    )
    builder.adjust(3, 1)
    
    return builder.as_markup()    

def support(i18n: TranslatorRunner) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(
                text=i18n.get('inl-support'),
                url=f'https://t.me/if_hello?text={i18n.get('support-text')}',
                icon_custom_emoji_id='5445180381345097307',
                style='success'
            )],
            [InlineKeyboardButton(
                text=i18n.get('inl-back'),
                callback_data='main:settings',
                icon_custom_emoji_id='5792075045777982316'
            )]
        ]
    )
    
def profile(i18n: TranslatorRunner) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(
                text=i18n.get('invite-friend'),
                url=f'https://t.me/share/url?url=Bot: @MySecretSanta_Robot&text={i18n.get('invite-text')}',
                icon_custom_emoji_id='5449800250032143374',
                style='danger'
            )],
            [InlineKeyboardButton(
                text=i18n.get('inl-back'),
                callback_data='back:main',
                icon_custom_emoji_id='5792075045777982316'
            )]
        ]
    )
    
def cancel(i18n: TranslatorRunner) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    
    builder.button(
        text=i18n.get('inl-cancel'),
        callback_data='back:main',
        icon_custom_emoji_id='4956337889593000947',
        style='danger'
    )
    
    return builder.as_markup()


def rooms(i18n: TranslatorRunner) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(
                text=i18n.get('create-room'),
                callback_data='room:create',
                icon_custom_emoji_id='5382357040008021292',
                style='danger'),
            InlineKeyboardButton(
                text=i18n.get('my-rooms'),
                callback_data='room:my',
                icon_custom_emoji_id='5264919878082509254',
                style='danger')],
            [InlineKeyboardButton(
                            text=i18n.get('invite-room'),
                            callback_data='room:invite',
                            icon_custom_emoji_id='5792075045777982316'
                        )],
            [InlineKeyboardButton(
                text=i18n.get('inl-back'),
                callback_data='back:main',
                icon_custom_emoji_id='5792075045777982316'
            )]
        ]
    )


async def my_rooms(session: AsyncSession, tg_id: int, i18n: TranslatorRunner):
    builder = InlineKeyboardBuilder()

    rooms_db = await req.get_rooms(session, tg_id)

    for room_id, name in rooms_db:
        builder.button(
            text=name,
            callback_data=MyRoomsCallback(room_id=room_id).pack(),
            icon_custom_emoji_id='5792075045777982316',
            style='danger'
        )



    builder.button(
        text=i18n.get('inl-back'),
        callback_data='room:back',
        icon_custom_emoji_id='5792075045777982316'
    )