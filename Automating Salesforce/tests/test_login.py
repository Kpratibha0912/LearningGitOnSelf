import json

import pytest

from pages.login import Login

# testdata_file_path = "./data/test_data.json"
# with open(testdata_file_path) as f:
#     testdata = json.load(f)
#     test_list = testdata["data"]

# @pytest.mark.parametrize("test_list_item", test_list)
# def test_login(browserInstance, test_list_item):
#     driver = browserInstance
#     driver.get(test_list_item["url"])
#     login = Login(driver)
#     home_page = login.login_to_salesforce(test_list_item["username"], test_list_item["password"])
#     # home_page.clickOnObject("Account")

