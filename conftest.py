import pytest
from pages.orangehrm_login_page import LoginPage


@pytest.fixture
def login_page(page):
    login_page = LoginPage(page)
    login_page.navigate_to_login_page()
    return login_page