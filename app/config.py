from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict,
)  # ojo, estas librerias son el método pydantico del os.get_env, mejoran rendimiento y velocidad


# se define la clase Settings que parsea automaticamente el .env del root de formq que secret_key = SECRET_KEY
# obivo despues de entra con Settings.secret_key


class Settings(BaseSettings):
    """clase para definir y ocnsumir variables del .env (por debajo usa os.environ).
    ojo, pydantic no reconoce mayusc o minusc pero si se usan en otros modulos, si tiene que venir tal cual se declare en la clase"""

    secret_key: str  # auth
    algorithm: str  # auth
    access_token_expire_minutes: str  # auth
    ENVIRONMENT: str  # middleware
    ALLOWED_HOSTS: list[str]  # middleware
    ALLOWED_ORIGINS: list[str]  # middleware

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
