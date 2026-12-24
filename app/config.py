from pydantic_settings import BaseSettings, SettingsConfigDict #ojo, estas librerias son el método pydantico del os.get_env, mejoran rendimiento y velocidad


# se define la clase Settings que parsea automaticamente el .env del root de formq que secret_key = SECRET_KEY
# obivo despues de entra con Settings.secret_key
    
class Settings(BaseSettings):
    secret_key: str
    algorithm: str
    access_token_expire_minutes: str
    postgres_enviroment:str

    model_config = SettingsConfigDict(env_file=".env",extra="ignore")