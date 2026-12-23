from aiogram import Router

from handlers.user import (
    profile,
    room,
    settings,
)

from . import (
    common,
)


def get_routers()->list[Router]:
    return [
        common.common,
        settings.settings,
        room.room,
        profile.profile,
    ]