import time

from playwright.sync_api import Playwright, expect
from playwright.sync_api import Page

def test_playwrightBasics(playwright):
    # This invokes the engine. By default, playwright runs the test in headless mode
    browser = playwright.chromium.launch(headless = False)
    context = browser.new_context() #This opens browser in incongito mode
    page = context.new_page() #This opens new page
    page.goto("https://www.rahulshettyacademy.com")

# If there are scenarios where we need to run the test in chrome or edge in headless mode, there is a shortcut that can be used. Instead of writing all the above lines of code, we can use the below code
def test_playwrightLaunchingBrowserShortcut(page:Page): #here page: Page means, page fixture from Page class
    page.goto("https://www.rahulshettyacademy.com")

# But if you have to run the test on different browser or in headed mode, we can't go with this shortcut. For that we will have to follow the first test method.

# Also, we would need to explicitly import the pages fixture

# If you want to use the shortcut function to launch desired browser with headed mode, you can go to the configuration and add this argument by right-clicking on the run button for that function, so then if you want to have a customized run

def test_checkingLocators(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")

    # page.get_by_label("Username:").fill("rahulshettyacademy")
    # page.get_by_label("Password:").fill("learning")
    # page.get_by_label("Admin").click()
    # page.get_by_role("combobox").select_option("consult")
    page.locator("//input[@id = 'username']").fill("rahulshettyacademy")
    page.locator("//input[@id = 'password']").fill("Learning@830$3mK2")
    page.locator("//select[@class = 'form-control']").select_option("teach")
    page.locator("//input[@id= 'terms']").check()
    page.locator("//input[@id= 'signInBtn']").click()
    # expect(page.get_by_text("Incorrect username/password.")).to_be_visible()

    iphone_product = page.locator("//app-card").filter(has_text="iphone X")
    iphone_product.locator("//button").click()
    page.locator("//a[@class = 'nav-link btn btn-primary']").click()
    time.sleep(3)
    # product_list = page.locator("//app-card").all() #.all() is for getting all the elements with this locator which in turn gives list of elements which can be iterated to find the expected element

    # for product in product_list:
    #     p = product.locator("//h4").text_content()
    #     # print(p)
    #     if p == "Blackberry":
    #         print(p)
    #         product.locator("//button").click()
    #         # break
    # page.locator("//a[@class = 'nav-link btn btn-primary']").click()
    time.sleep(3)

