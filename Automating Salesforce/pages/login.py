from selenium.webdriver.common.by import By

from pages.homePage import HomePage


class Login:
    def __init__(self, driver):
        self.driver = driver
        self.loginUsername = (By.XPATH, "//input[@id = 'username']")
        self.loginPassword = (By.XPATH, "//input[@id = 'password']")
        self.loginButton = (By.XPATH, "//input[@id = 'Login']")

    def login_to_salesforce(self, username, password):
        self.driver.find_element(*self.loginUsername).send_keys(username)
        self.driver.find_element(*self.loginButton).click()
        self.driver.find_element(*self.loginPassword).send_keys(password)
        self.driver.find_element(*self.loginButton).click()
        return HomePage(self.driver)

