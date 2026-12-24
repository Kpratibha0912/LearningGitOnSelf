import time

from pages.homePage import HomePage


def test_account_creation(browserInstance):
    driver, home_page = browserInstance
    home_page.clickOnAccountObject()
    home_page.createNewAccount()
    home_page.validate_account_created()
