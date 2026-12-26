from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_env: str = "development"
    channel_id: str = "UCQE4TOUDYwx2ZeRevDti8kA"
    production_languages: str = "en,hi,mr,hinglish"
    shorts_per_day: int = 2
    long_videos_per_week: int = 1
    auto_publish: bool = False
    openai_api_key: str = ""
    script_model: str = "gpt-4o-mini"
    tts_model: str = "tts-1"
    tts_voice: str = "alloy"
    youtube_client_secrets_file: str = "client_secrets.json"
    youtube_token_file: str = "token.json"
    database_url: str = "sqlite:///./factory.db"
    media_dir: str = "media"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @property
    def languages(self) -> list[str]:
        return [x.strip() for x in self.production_languages.split(",") if x.strip()]

    @property
    def sqlite_path(self) -> str:
        prefix = "sqlite:///"
        return self.database_url[len(prefix):] if self.database_url.startswith(prefix) else "factory.db"

settings = Settings()
