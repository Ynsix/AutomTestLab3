"""Корзина."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    ITEM_NAME = (By.CSS_SELECTOR, ".cart_item .inventory_item_name")

    def item_names(self):
        return [item.text for item in self.all_visible(self.ITEM_NAME)]
