from playwright.sync_api import Page
import pytest

def test_login_page(page: Page):
    page.goto("https://login.salesforce.com/")
    page.locator("//input[@id = 'username']").fill("pratibha.k0912@agentforce.com")
    page.get_by_role("button", name="Log In").click()
    page.locator("//input[@id = 'password']").fill("Pratz@0912")
    page.get_by_role("button", name="Log In").click()