# Автотесты saucedemo.com с запуском в GitHub Actions

Учебный проект к лабораторной работе № 3: Python, pytest, Selenium, Allure.

| Файл | Что внутри |
| --- | --- |
| `tests/base_test.py` | базовый класс: браузер до теста, скриншот и закрытие после |
| `tests/conftest.py` | подготовка всего запуска |
| `tests/` | тесты |
| `data/login_data.py` | данные для параметризованного входа |
| `pages/` | страницы сайта: локаторы и действия |
| `config.toml` | адрес сайта и время ожидания |
| `.github/workflows/` | сборка в GitHub Actions |
| `.githooks/pre-commit` | проверка кода и smoke-тесты перед коммитом |

## Запуск в Windows

Нужны Python 3.11 или новее и Google Chrome.

- `run_smoke.bat` запускает только группу smoke;
- `run_tests.bat` запускает все тесты;
- `run_tests.bat regression` запускает выбранную группу.

Проверка перед коммитом включается командой `git config core.hooksPath .githooks`.

## Когда запускаются тесты на GitHub

| Событие | Что запускается |
| --- | --- |
| push в любую ветку | smoke |
| pull request в main | smoke и regression параллельно |
| каждую ночь или вручную | все тесты и публикация отчёта на GitHub Pages |
