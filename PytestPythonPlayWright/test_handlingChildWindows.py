import time

from playwright.sync_api import Page, expect


def test_childWindowHandling(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    with page.expect_popup() as new_page_info:
        page.get_by_role("link", name="Free Access to InterviewQues/ResumeAssistance/Material").click()
        child_page = new_page_info.value
        child_page.get_by_role("link", name = "Home").click()
        time.sleep(3)

def test_alertboxHandling(page: Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    # The below line of code is to capture the dialog box and hit "okay" when it appears. Lambda is used for writing a one-liner function to accept the dailog. Here second argument has to be a function, since we don't want to define a function with all steps, we go for lambda
    page.on("dialog", lambda dialog: dialog.accept())
    page.get_by_role("button", name = "Confirm").click()

# Handling frames
    page_frame = page.frame_locator("//iframe[@id = 'courses-iframe']")
    page_frame.get_by_role("link", name = "Learning paths").click()

def test_handlingWebTables(page: Page):
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    column_locator = page.locator("th")
    column_value = 0
    for column in range(column_locator.count()):
        if column_locator.nth(column).filter(has_text="Price").count() > 0:
            column_value = column
            print(column_value)
            break

    row_locator = page.locator("//tr").filter(has_text="Strawberry")
    expect(row_locator.locator("//td").nth(column_value)).to_contain_text("23")

