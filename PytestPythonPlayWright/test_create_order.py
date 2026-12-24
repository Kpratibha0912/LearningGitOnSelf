import time

from playwright.sync_api import Page, Playwright, expect

from utils.apiBase import WebAPIBase


def test_create_order(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    obj = WebAPIBase()
    order_id = obj.create_order(playwright)

    # validate if the orderId is visible in the order history page table
    # Step - 1 : Login to the website
    page.goto("https://rahulshettyacademy.com/client")
    page.locator("//input[@id = 'userEmail']").fill("rahulshetty@gmail.com")
    page.locator("//input[@id = 'userPassword']").fill("Iamking@000")
    page.get_by_role("button", name = "Login").click()

    # Step 2 - Go to the Order history page
    page.get_by_role("button", name = "ORDERS").click()
    # column_index = 0
    # for columns in range(page.locator("//th").count()):
    #     if page.locator("//th").nth(columns).filter(has_text="Order Id"):
    #         column_index = columns
    #         break

    page.locator("//tr").filter(has_text=order_id).get_by_role("button", name = "View").click()
    expect(page.get_by_text("Thank you for Shopping With Us")).to_be_visible()
    time.sleep(3)

