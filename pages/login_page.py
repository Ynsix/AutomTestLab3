"""Страница входа."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.NAME, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, ".submit-button-broken")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def login(self, username, password):
        self.visible(self.USERNAME).send_keys(username)
        self.visible(self.PASSWORD).send_keys(password)
        self.click(self.LOGIN_BUTTON)

    def error_text(self):
        return self.visible(self.ERROR).text

    def is_open(self):
        return self.visible(self.LOGIN_BUTTON).is_displayed()
