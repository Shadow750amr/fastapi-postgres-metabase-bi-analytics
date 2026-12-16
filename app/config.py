from pydantic_settings import BaseSettings, SettingsConfigDict


# se define la clase Settings que parsea automaticamente el .env del root de formq que secret_key = SECRET_KEY
# obivo despues de entra con Settings.secret_key
class Settings(BaseSettings):
    secret_key: str
    algorithm: str
    access_token_expire_minutes: str

    model_config = SettingsConfigDict(env_file=".env")