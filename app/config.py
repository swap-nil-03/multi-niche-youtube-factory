from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_env: str = "development"
    channel_id: str = "UCQE4TOUDYwx2ZeRevDti8kA"
    production_languages: str = "en,hi,mr,hinglish"
    shorts_per_day: int = 2
    long_videos_per_week: int = 1
    auto_publish: bool = False
    openai_api_key: str = ""
    youtube_client_secrets_file: str = "client_secrets.json"
    youtube_token_file: str = "token.json"
    database_url: str = "sqlite:///./factory.db"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @property
    def languages(self) -> list[str]:
        return [x.strip() for x in self.production_languages.split(",") if x.strip()]

settings = Settings()
