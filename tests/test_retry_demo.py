"""Пример нестабильного теста: первые две попытки падают, третья проходит."""

import allure
import pytest

attempts = []


@allure.feature("Перезапуск")
@allure.title("Нестабильный тест проходит с третьей попытки")
@pytest.mark.retry_demo
def test_unstable():
    attempts.append("попытка")

    assert len(attempts) == 3, f"Неудачная попытка № {len(attempts)}"
