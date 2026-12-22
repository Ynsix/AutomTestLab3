"""Пять основных проверок магазина."""

import allure
import pytest

from pages.cart_page import CartPage
from pages.login_page import LoginPage
from tests.base_test import BaseTest

BACKPACK = "Sauce Labs Backpack"


@allure.feature("Магазин")
@pytest.mark.regression
class TestStore(BaseTest):
    @allure.title("Вход открывает список товаров")
    @pytest.mark.smoke
    @pytest.mark.order(1)
    def test_login(self):
        assert len(self.login().names()) == 6

    @allure.title("Товар добавляется в корзину")
    @pytest.mark.smoke
    @pytest.mark.order(2)
    def test_add_to_cart(self):
        inventory = self.login()

        inventory.press_product_button(BACKPACK)

        assert inventory.cart_count() == 1
        inventory.open_cart()
        assert self.open_page(CartPage).item_names() == [BACKPACK]

    @allure.title("Товар удаляется из корзины")
    @pytest.mark.order(3)
    def test_remove_from_cart(self):
        inventory = self.login()
        inventory.press_product_button(BACKPACK)
        assert inventory.cart_count() == 1

        inventory.press_product_button(BACKPACK)

        assert inventory.cart_count() == 0

    @allure.title("Сортировка по цене от дорогих к дешёвым")
    @pytest.mark.order(4)
    def test_sort_by_price(self):
        inventory = self.login()

        inventory.sort_by("hilo")

        prices = inventory.prices()
        assert prices == sorted(prices, reverse=True)

    @allure.title("Выход возвращает на страницу входа")
    @pytest.mark.order(5)
    def test_logout(self):
        self.login().logout()

        assert self.open_page(LoginPage).is_open()
