import pytest

from pages.login_page import LoginPage
from utils.test_data import (
    VALID_USERNAME,
    VALID_PASSWORD,
    INVALID_USERNAME,
    INVALID_PASSWORD,
    LOCKED_USERNAME,
    INVALID_LOGIN_DATA
)


def test_valid_login(driver):
    login_page = LoginPage(driver)

    login_page.login(VALID_USERNAME, VALID_PASSWORD)

    assert "inventory" in driver.current_url


def test_invalid_login(driver):
    login_page = LoginPage(driver)

    login_page.login(INVALID_USERNAME, INVALID_PASSWORD)

    error_message = login_page.get_error_message()

    assert "Username and password do not match" in error_message


def test_locked_out_user(driver):
    login_page = LoginPage(driver)

    login_page.login(LOCKED_USERNAME, VALID_PASSWORD)

    error_message = login_page.get_error_message()

    assert "locked out" in error_message.lower()


def test_empty_credentials(driver):
    login_page = LoginPage(driver)

    login_page.login("", "")

    error_message = login_page.get_error_message()

    assert "Username is required" in error_message


@pytest.mark.parametrize(
    "username, password",
    INVALID_LOGIN_DATA
)
def test_invalid_login_data(driver, username, password):
    login_page = LoginPage(driver)

    login_page.login(username, password)

    error_message = login_page.get_error_message()

    assert error_message != ""