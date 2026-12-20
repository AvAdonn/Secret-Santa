from aiogram.fsm.state import State, StatesGroup 

class ProfileState(StatesGroup):
    profile_name = State()
    profile_age = State()
    profile_description = State()