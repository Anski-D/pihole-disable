from typing import Annotated
from functools import lru_cache

from pydantic import AfterValidator, BaseModel, Field, computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict


def validate_client(client: str) -> str | None:
    if _check_client(client):
        return client

    return None


def _check_client(client: str) -> bool:
    if len(client) > 4 * 3 + 3:
        return False

    if len(client_parts := client.split(".")) != 4:
        return False

    if any(not part.isdigit() for part in client_parts):
        return False

    return not any(not 0 <= int(part) < 256 for part in client_parts)


class Settings(BaseSettings):
    api_url: str
    pihole_url: str

    model_config = SettingsConfigDict(env_file=".env")


@lru_cache
def get_settings() -> Settings:
    return Settings()


class DnsStatus(BaseModel):
    blocking: bool
    timer: float | int = Field(ge=0)


class ClientStatus(BaseModel):
    client: str
    timer: float | int = Field(ge=0)

    @computed_field
    @property
    def blocking(self) -> bool:
        return not self.timer > 0


class DisableRequest(BaseModel):
    device: bool = False
    client: Annotated[str, AfterValidator(validate_client)] | None = None
    period: int = Field(ge=0)
