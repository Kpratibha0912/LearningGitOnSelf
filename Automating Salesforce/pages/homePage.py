import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class HomePage:
    def __init__(self, driver):
        self.driver = driver
        self.showNavigationMenu = (By.XPATH, "//div[@class = 'slds-context-bar__icon-action']")
        self.newAccountButton = (By.XPATH, "//a[@title = 'New']")
        self.accountName = (By.XPATH, "//input[@name= 'Name']")
        self.ownershipDropdown = (By.XPATH, "//button[@aria-label= 'Ownership']")
        self.descriptionTextArea = (By.XPATH, "//div[@data-target-selection-name= 'sfdc:RecordField.Account.Description']//textarea")
        self.saveButton = (By.XPATH, "//button[@name = 'SaveEdit']")
        self.accountCreated = (By.XPATH, "//div[@class = 'slds-media']/div//h1")


    def clickOnAccountObject(self):
        # Wait until the Menu dropdown is visible
        wait = WebDriverWait(self.driver, 10)
        wait.until(expected_conditions.presence_of_element_located(self.showNavigationMenu))

        # click on the dropdown
        self.driver.find_element(*self.showNavigationMenu).click()

        # let the options be loaded
        wait.until(expected_conditions.presence_of_element_located((By.XPATH, "//ul[@aria-label = 'Navigation Menu']/li//a")))
        objectsAvailable = self.driver.find_elements(By.XPATH, "//ul[@aria-label = 'Navigation Menu']/li//a")
        for object in objectsAvailable:
            if object.text == "Accounts":
                object.click()
                break

    def createNewAccount(self):
        self.driver.find_element(*self.newAccountButton).click()
        self.driver.find_element(*self.accountName).send_keys("Test Account")

        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center', inline: 'nearest'});",self.driver.find_element(*self.ownershipDropdown))

        self.driver.find_element(*self.ownershipDropdown).click()

        ownershipOptions = self.driver.find_elements(By.XPATH,"//div[@aria-label= 'Ownership']/lightning-base-combobox-item/span[2]")

        wait = WebDriverWait(self.driver, 10)
        wait.until(expected_conditions.presence_of_element_located((By.XPATH, "//div[@aria-label= 'Ownership']/lightning-base-combobox-item/span[2]")))

        for option in ownershipOptions:
            if option.text == "Public":
                option.click()
                break

        self.driver.execute_script("arguments[0].scrollIntoView({block: 'end', inline: 'nearest'});", self.driver.find_element(*self.descriptionTextArea))
        self.driver.find_element(*self.descriptionTextArea).send_keys("Creating test account for automation practise")
        self.driver.find_element(*self.saveButton).click()

    def validate_account_created(self):
        accountName = self.driver.find_element(*self.accountCreated).text
        assert accountName == "Test Account"




