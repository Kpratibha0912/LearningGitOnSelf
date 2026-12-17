from playwright.sync_api import Page

from pages.HomePage import timestamp


class ContactsFromAccountsPage:
    def __init__(self, page: Page):
        self.page = page
        self.actions_on_contacts = page.get_by_role("button", name="Show actions for Contacts")
        self.new_button = page.get_by_role("menuitem", name="New")
        self.first_name = page.get_by_placeholder("First Name")
        self.last_name = page.get_by_placeholder("Last Name")
        self.mobile_phone = page.locator("//input[@name='MobilePhone']")
        self.email = page.get_by_placeholder("name@example.com")
        self.description = page.locator("//records-record-layout-item[@field-label='Description']//lightning-textarea/div/textarea")
        self.save_button = page.locator("//button[text()='Save']")


    def click_on_options_button(self):
        self.actions_on_contacts.click()
        self.new_button.click()

    def create_contact(self):
        self.first_name.fill("Auto_Test_")
        self.last_name.fill(f"{timestamp}")
        self.mobile_phone.fill("9988009988")
        self.email.fill("test123@nomail.com")
        self.description.fill("Test Data, please ignore!")
        self.save_button.click()

