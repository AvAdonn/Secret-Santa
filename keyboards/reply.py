from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
)

from aiogram.utils.keyboard import ReplyKeyboardBuilder

from fluentogram import TranslatorRunner

def main_kb(i18n: TranslatorRunner) -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(
                text=i18n.get('btn-room'),
                icon_custom_emoji_id='5240497899468498934'
                )],
            [KeyboardButton(
                text=i18n.get('btn-settings'), 
                icon_custom_emoji_id='5398095118735521227'
                ), KeyboardButton(
                    text=i18n.get('btn-profile'),
                    icon_custom_emoji_id='6334526662188730033'
                    )],
        ],
        resize_keyboard=True,
    )