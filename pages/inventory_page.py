"""Страница со списком товаров."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    NAME = (By.CSS_SELECTOR, ".inventory_item_name")
    PRICE = (By.CSS_SELECTOR, ".inventory_item_price")
    IMAGE = (By.CSS_SELECTOR, "img.inventory_item_img")
    BUTTON = (By.TAG_NAME, "button")
    SORT = (By.CSS_SELECTOR, ".product_sort_container")
    CART_LINK = (By.CSS_SELECTOR, ".shopping_cart_link")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT = (By.ID, "logout_sidebar_link")

    @staticmethod
    def card_of(product_name):
        """Карточка ищется по тексту внутри неё. CSS так не умеет, поэтому здесь XPath."""
        return (
            By.XPATH,
            "//div[contains(@class, 'inventory_item_name')]"
            f"[normalize-space()='{product_name}']"
            "/ancestor::div[@class='inventory_item']",
        )

    def names(self):
        return [name.text for name in self.all_visible(self.NAME)]

    def prices(self):
        return [float(price.text.lstrip("$")) for price in self.all_visible(self.PRICE)]

    def different_images(self):
        """Сколько разных картинок у товаров на странице."""
        images = self.wait_for(EC.presence_of_all_elements_located, self.IMAGE)
        return len({image.get_attribute("src") for image in images})

    def press_product_button(self, product_name):
        """Нажимает «Add to cart», а если товар уже в корзине, то «Remove»."""
        self.visible(self.card_of(product_name)).find_element(*self.BUTTON).click()

    def cart_count(self):
        badges = self.driver.find_elements(*self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    def sort_by(self, value):
        Select(self.visible(self.SORT)).select_by_value(value)

    def open_cart(self):
        self.click(self.CART_LINK)

    def logout(self):
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT)
