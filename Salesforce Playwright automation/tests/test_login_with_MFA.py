from playwright.sync_api import Page

from pages.LoginPage import LoginPage

def test_login_with_MFA(page: Page):
    login_page = LoginPage(page)
    home_page = login_page.run_salesforce_mfa_login()