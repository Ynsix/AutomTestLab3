"""Данные для параметризованных тестов входа."""

from dataclasses import dataclass

PASSWORD = "secret_sauce"
STANDARD_USER = "standard_user"


@dataclass(frozen=True)
class LoginCase:
    user: str
    timeout: int | None = None  # None: обычное время ожидания из config.toml
    same_images: bool = False
    error: str = ""


class LoginData:
    SUCCESS = [
        LoginCase(STANDARD_USER),
        LoginCase("problem_user", same_images=True),
        LoginCase("performance_glitch_user", timeout=30),
    ]
    FAILURE = [
        LoginCase(
            "locked_out_user",
            error="Epic sadface: Sorry, this user has been locked out",
        ),
    ]
