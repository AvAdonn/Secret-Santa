from aiogram import Router

from . import (
    common,
)


def get_routers()->list[Router]:
    return [
        common.common,
    ]