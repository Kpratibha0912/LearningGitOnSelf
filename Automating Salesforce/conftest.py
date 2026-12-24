import json
import time

import pytest
from selenium import webdriver
from selenium.webdriver import ActionChains, Keys

from pages.login import Login


def pytest_addoption(parser):
    parser.addoption("--browser_name", action = "store", default = "chrome", help = "browser name")

testdata_file_path = "./data/test_data.json"
with open(testdata_file_path) as f:
    testdata = json.load(f)
    test_list = testdata["data"]

@pytest.fixture
def browserInstance(request):
    browserName = request.config.getoption("--browser_name")
    if browserName == "chrome":
        driver = webdriver.Chrome()

    elif browserName == "firefox":
        driver = webdriver.Firefox()
    elif browserName == "edge":
        driver = webdriver.Edge()
    # driver.delete_all_cookies()
    driver.maximize_window()
    driver.implicitly_wait(5)
    driver.get(test_list["url"])
    login = Login(driver)
    home_page = login.login_to_salesforce(test_list["username"], test_list["password"])


    # -----------------------------------------
    # AFTER successful Salesforce login
    # Block notifications for Salesforce only
    # -----------------------------------------
    salesforce_origin = driver.current_url.split("/lightning")[0]

    driver.execute_cdp_cmd(
        "Browser.setPermission",
        {
            "permission": {"name": "notifications"},
            "setting": "denied",
            "origin": salesforce_origin
        }
    )

    # to close all the tabs shift+w
    ActionChains(driver) \
        .key_down(Keys.SHIFT) \
        .send_keys("w") \
        .key_up(Keys.SHIFT) \
        .perform()


    yield driver, home_page
    driver.quit()
