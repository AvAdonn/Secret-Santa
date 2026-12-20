from enum import StrEnum


class RoomStatus(StrEnum):
    OPEN = 'open'
    STARTED = 'started'
    FINISHED = 'finished'

class UserRole(StrEnum):
    USER = 'user'
    ADMIN = 'admin'
    
class UserLang(StrEnum):
    UK = 'uk'
    EN = 'en'
    RU = 'ru'