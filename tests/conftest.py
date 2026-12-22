"""Подготовка всего запуска (аналог @BeforeSuite) и отметка об упавших тестах."""

import pytest

from browser import install_driver
from settings import SCREENSHOTS, load_settings

FAILED = pytest.StashKey[bool]()


def pytest_configure(config):
    """Выполняется один раз, ещё до запуска параллельных процессов."""
    if not hasattr(config, "workerinput"):
        SCREENSHOTS.mkdir(exist_ok=True)
        install_driver()


@pytest.fixture(scope="session")
def settings():
    return load_settings()


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    report = yield
    if report.failed:
        item.stash[FAILED] = True
    return report
