from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.exceptions import TelegramBadRequest
import database.requests as req
from database.models import Users

import logging

room = Router(name='room')