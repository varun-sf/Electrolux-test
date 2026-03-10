import pytest
import requests


@pytest.fixture(scope="session")
def base_url():
    return "https://jsonplaceholder.typicode.com"


@pytest.fixture(scope="session")
def posts_url(base_url):
    return f"{base_url}/posts"


@pytest.fixture
def session():
    return requests.Session()

