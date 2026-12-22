"""Запуск браузера."""

import os

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

DRIVER_VARIABLE = "CHROMEDRIVER"


def install_driver() -> None:
    """Скачивает драйвер и запоминает путь, чтобы параллельные процессы не качали его снова."""
    if DRIVER_VARIABLE not in os.environ:
        os.environ[DRIVER_VARIABLE] = ChromeDriverManager().install()


def start_chrome(headless: bool) -> webdriver.Chrome:
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1280,900")
    if headless:
        options.add_argument("--headless=new")
    # Без этого Chrome поверх страницы предупреждает, что пароль secret_sauce ненадёжен
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )
    return webdriver.Chrome(service=Service(os.environ[DRIVER_VARIABLE]), options=options)
