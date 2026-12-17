import time

from playwright.sync_api import Page, expect

from pages.ContactFromAccountsPage import ContactsFromAccountsPage
from pages.HomePage import HomePage
from pages.LoginPage import LoginPage


def test_account_creation(page, cleanup_test_data):
    # login_page = LoginPage(page)
    # home_page = login_page.run_salesforce_mfa_login()
    home_page = HomePage(page)
    home_page.go_to_home_page()
    home_page.close_all_open_tabs()
    home_page.click_on_Navigation_Menu_Button()
    home_page.select_accounts_object()
    home_page.create_new_account()
    home_page.go_to_details_tab()
    home_page.click_on_Navigation_Menu_Button()
    home_page.select_accounts_object()


def test_contact_creation_from_accounts(page, cleanup_test_data):
    home_page = HomePage(page)
    home_page.go_to_home_page()
    home_page.close_all_open_tabs()
    home_page.click_on_Navigation_Menu_Button()
    home_page.select_accounts_object()
    home_page.create_new_account()
    contact_obj = ContactsFromAccountsPage(page)
    contact_obj.click_on_options_button()
    contact_obj.create_contact()



