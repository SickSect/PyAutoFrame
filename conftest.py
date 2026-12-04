import pytest

from config.config import StandConfig


def pytest_addoption(parser):
    parser.addoption("--stand", default="dev", help="dev / stage")
    parser.addoption("--certs", default="dev", help="dev / stage")

@pytest.fixture(scope="session")
def stand_config(request):
    return StandConfig(request.config.getoption("--stand"))
