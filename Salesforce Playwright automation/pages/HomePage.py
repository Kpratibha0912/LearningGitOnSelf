from more_itertools.more import nth_product
from playwright.sync_api import Page
from datetime import datetime
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

class HomePage:
    def __init__(self, page: Page):
        self.page = page
        self.navigation_button = page.get_by_role("button", name="Show Navigation Menu")
        self.accounts_object = page.locator("//div[@id='navMenuList']//li")
        self.accounts_new_button = page.locator("//div[@title = 'New']")
        self.account_name = page.locator("//input[@name= 'Name']")
        self.account_active_combobox = page.get_by_role("combobox", name="Active")
        self.account_save_button = page.locator("//button[text()='Save']")
        # self.account_details_tab = page.locator("//div[@class='slds-tabs_card']//ul/li[@title='Details']")
        self.details_tab = page.get_by_role("tab", name="Details")
        self.list_of_accounts = page.get_by_role("row", name="Test Account")
        self.rows = page.locator("//tbody/tr")

    def go_to_home_page(self):
        self.page.goto("https://orgfarm-538481fc1b-dev-ed.develop.lightning.force.com/lightning/page/home")

    def close_all_open_tabs(self):
        self.page.keyboard.press("Shift+w")

    def click_on_Navigation_Menu_Button(self):
        self.navigation_button.click()

    def select_accounts_object(self):
        self.accounts_object.filter(has_text="Accounts").click()

    def create_new_account(self):
        self.accounts_new_button.click()
        self.account_name.fill(f"Auto_Test_{timestamp}")
        self.account_active_combobox.click()
        self.page.get_by_text("Yes", exact=True).click()
        self.account_save_button.click()

    def go_to_details_tab(self):
        self.details_tab.click()

    def select_contacts_object(self):
        self.accounts_object.filter(has_text="Contacts").click()




