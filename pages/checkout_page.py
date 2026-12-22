"""Оформление заказа."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    FINISH = (By.ID, "finish")
    RESULT = (By.CSS_SELECTOR, ".complete-header")

    def fill_buyer(self, first_name, last_name, postal_code):
        self.visible(self.FIRST_NAME).send_keys(first_name)
        self.visible(self.LAST_NAME).send_keys(last_name)
        self.visible(self.POSTAL_CODE).send_keys(postal_code)
        self.click(self.CONTINUE)

    def finish(self):
        self.click(self.FINISH)

    def result_text(self):
        return self.visible(self.RESULT).text
