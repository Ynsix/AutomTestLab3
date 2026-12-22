"""Чтение настроек и папки для результатов."""

import os
import tomllib
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).parent
SCREENSHOTS = ROOT / "screenshots"


@dataclass(frozen=True)
class Settings:
    base_url: str
    timeout: int
    headless: bool


def load_settings() -> Settings:
    values = tomllib.loads((ROOT / "config.toml").read_text(encoding="utf-8"))
    return Settings(
        base_url=os.getenv("BASE_URL", values["base_url"]),
        timeout=values["timeout"],
        headless=os.getenv("HEADLESS") == "1",
    )
