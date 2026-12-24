import pytest

from playwright.sync_api import Page, Browser


def test_verifying_pyini(page: Page):
    page.goto("https://rahulshettyacademy.com/")
    page.locator("//a[@href ='/course-library']").click()

def test_validating_browser_context(browser: Browser):
    context1 = browser.new_context()
    page1 = context1.new_page()
    page1.goto("https://rahulshettyacademy.com/")

    context2 = browser.new_context()
    page2 = context2.new_page()
    page2.goto("https://google.com/")