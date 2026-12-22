"""Базовый класс: браузер до теста, скриншот и закрытие после."""

import threading

import allure
import pytest

from browser import start_chrome
from data.login_data import PASSWORD, STANDARD_USER
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from settings import SCREENSHOTS
from tests.conftest import FAILED


class BaseTest:
    _storage = threading.local()  # у каждого потока свой браузер

    @property
    def driver(self):
        return self._storage.driver

    @pytest.fixture(autouse=True)
    def browser(self, settings, request):
        """До yield аналог @BeforeMethod, после него аналог @AfterMethod."""
        request.node.stash[FAILED] = False
        self.settings = settings
        self._storage.driver = start_chrome(settings.headless)
        try:
            self.driver.get(settings.base_url)
            yield
            if request.node.stash[FAILED]:
                self._save_screenshot(request.node.name)
        finally:
            self.driver.quit()

    def _save_screenshot(self, test_name):
        image = self.driver.get_screenshot_as_png()
        (SCREENSHOTS / f"{test_name}.png").write_bytes(image)
        allure.attach(image, "Экран в момент падения", allure.attachment_type.PNG)

    def open_page(self, page_class, timeout=None):
        return page_class(self.driver, timeout or self.settings.timeout)

    def login(self, user=STANDARD_USER, timeout=None):
        """Входит на сайт и возвращает страницу товаров."""
        self.open_page(LoginPage).login(user, PASSWORD)
        return self.open_page(InventoryPage, timeout)
