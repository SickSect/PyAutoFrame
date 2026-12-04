import httpx
import pytest

from config.config import StandConfig


def pytest_addoption(parser):
    parser.addoption("--stand", default="dev", help="dev / stage")


@pytest.fixture(scope="session")
def stand_config(request):
    return StandConfig(request.config.getoption("--stand"))


@pytest.fixture(scope="session")
def api_client(stand_config):
    with httpx.Client(base_url=stand_config["api.main"], timeout=10) as client:
        yield client
