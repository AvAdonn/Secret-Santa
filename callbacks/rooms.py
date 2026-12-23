from aiogram.filters.callback_data import CallbackData


class MyRoomsCallback(CallbackData, prefix='rooms'):
    room_id: str