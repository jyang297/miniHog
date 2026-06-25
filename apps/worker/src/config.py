from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    kafka_bootstrap_servers: str = "localhost:9092"
    kafka_events_topic: str = "events"
    kafka_consumer_group: str = "mini-posthog-worker"
    clickhouse_host: str = "localhost"
    clickhouse_port: int = 8123
    clickhouse_database: str = "default"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
