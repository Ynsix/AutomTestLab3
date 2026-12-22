"""Новые тесты: фильтр по названию и оформление заказа."""

import allure
import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from tests.base_test import BaseTest


@allure.feature("Покупка")
@pytest.mark.regression
class TestPurchase(BaseTest):
    @allure.title("Фильтр по названию от Z до A")
    def test_filter_by_name(self):
        inventory = self.login()

        inventory.sort_by("za")

        names = inventory.names()
        assert names == sorted(names, reverse=True)

    @allure.title("Оформление заказа")
    def test_checkout(self):
        inventory = self.login()
        inventory.press_product_button("Sauce Labs Backpack")
        inventory.open_cart()
        self.open_page(CartPage).checkout()
        checkout = self.open_page(CheckoutPage)

        checkout.fill_buyer("Иван", "Петров", "101000")
        checkout.finish()

        assert checkout.result_text() == "Thank you for your order!"
