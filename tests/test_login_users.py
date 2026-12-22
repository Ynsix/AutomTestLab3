"""Вход под разными пользователями. Данные лежат в классе LoginData."""

import allure
import pytest

from data.login_data import LoginData
from pages.login_page import LoginPage
from tests.base_test import BaseTest


def user_name(case):
    return case.user


@allure.feature("Вход")
@pytest.mark.regression
class TestLoginUsers(BaseTest):
    @allure.title("Успешный вход: {case.user}")
    @pytest.mark.parametrize("case", LoginData.SUCCESS, ids=user_name)
    def test_success(self, case):
        inventory = self.login(case.user, case.timeout)

        assert len(inventory.names()) == 6
        assert (inventory.different_images() == 1) == case.same_images

    @allure.title("Вход запрещён: {case.user}")
    @pytest.mark.parametrize("case", LoginData.FAILURE, ids=user_name)
    def test_failure(self, case):
        self.login(case.user)

        assert case.error in self.open_page(LoginPage).error_text()
