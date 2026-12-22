"""Общие действия для всех страниц."""

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:
    def __init__(self, driver: WebDriver, timeout: int):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def wait_for(self, condition, locator):
        """Ждёт условие, а при неудаче пишет в отчёт, какой элемент не найден."""
        return self.wait.until(condition(locator), f"элемент {locator} не найден")

    def visible(self, locator):
        return self.wait_for(EC.visibility_of_element_located, locator)

    def all_visible(self, locator):
        return self.wait_for(EC.visibility_of_all_elements_located, locator)

    def click(self, locator):
        self.wait_for(EC.element_to_be_clickable, locator).click()
