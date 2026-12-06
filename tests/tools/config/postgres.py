from pydantic import BaseModel, PostgresDsn


class PostgresClientTestConfig(BaseModel):
    """
    Конфигурация Postgres-клиента в тестовом окружении.

    Описывает сетевые параметры подключения
    к базе данных, независимо от конкретного клиента.
    Обеспечивает валидацию DSN
    """
    dsn: PostgresDsn
    echo: bool = True
