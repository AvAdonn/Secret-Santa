from aiogram import Router

from . import (
    common,
)
from handlers.user import (
    room,
    profile,
    settings,
)


def get_routers()->list[Router]:
    return [
        common.common,
        settings.settings,
        room.room,
        profile.profile,
    ]