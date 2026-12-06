from pydantic import BaseModel

from tests.schema.accounts import AccountTestSchema
from tests.schema.cards import CardTestSchema
from tests.schema.users import UserTestSchema


class UserDetailsTestSchema(BaseModel):
    """
    Тестовая схема детальной информации пользователя.
    """
    user: UserTestSchema
    accounts: list[AccountTestSchema]


class GetUserDetailsResponseTestSchema(BaseModel):
    """
    Схема ответа API при получении информации пользователя.
    """
    details: UserDetailsTestSchema


class AccountDetailsTestSchema(BaseModel):
    """
    Тестовая схема детальной информации по счету пользователя.
    """
    cards: list[CardTestSchema]
    account: AccountTestSchema


class GetAccountDetailsResponseTestSchema(BaseModel):
    """
    Схема ответа API при получении информации по счету пользователя.
    """
    details: AccountDetailsTestSchema
