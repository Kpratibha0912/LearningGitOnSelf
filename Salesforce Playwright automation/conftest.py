import re

import pytest
from playwright.sync_api import Playwright
from pages.LoginPage import LoginPage

# @pytest.fixture
# def browser_instance(playwright: Playwright):
#     browser = playwright.chromium.launch()
#     context = browser.new_context()
#     page = context.new_page()
#     yield page
#     context.close()
#     browser.close()


@pytest.fixture(scope="session")
def auth_state(browser, tmp_path_factory):
    path = tmp_path_factory.mktemp("auth") / "salesforce_session.json"
    # browser = playwright.chromium.launch()
    context = browser.new_context()
    page = context.new_page()
    LoginPage(page).run_salesforce_mfa_login()
    context.storage_state(path=str(path))
    context.close()
    return str(path)

@pytest.fixture
def browser_context_args(browser_context_args, auth_state):
    return {**browser_context_args, "storage_state": auth_state}


@pytest.fixture
def cleanup_test_data(page):
    print("Cleaning up test data.")
    yield

    # Cleanup happens after the test
    print("Starting Salesforce test data cleanup...")
    page.wait_for_load_state("domcontentloaded")

    iteration_sf = True
    while iteration_sf:

        # rows = page.locator("//tbody/tr")
        rows = page.locator("tbody tr").filter(has_text=re.compile(r"\bTest\b")).first
        found_test_data = False
        for i in range(rows.count()):
            if rows.count() > 0:
                row = rows.nth(i)
                if "Auto_Test_" in row.inner_text():
                    found_test_data = True
                    print(f"Deleting: {row.inner_text()}")
                    row.get_by_role("button", name="Show actions").click()
                    page.get_by_text("Delete", exact=True).click()
                    page.get_by_role("button", name="Delete", exact=True).click()
                    break

        if not found_test_data:
            # iteration_sf = False
            break

    print("Salesforce test data cleanup completed.")
