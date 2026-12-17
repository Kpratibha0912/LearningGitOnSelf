import os
import time

import pyotp
import pytest
from playwright.async_api import Playwright
from playwright.sync_api import sync_playwright, Page

from pages.HomePage import HomePage


class LoginPage:
    # Load your credentials from environment variables or define them securely

    def __init__(self, page):
        self.page = page
        self.SF_URL = "https://login.salesforce.com"
        self.SF_USERNAME = os.getenv("SF_USERNAME", "pratibha.k0912@agentforce.com")
        self.SF_PASSWORD = os.getenv("SF_PASSWORD", "Pratz@0912")
        # This is the secret key grabbed from Salesforce MFA setup
        self.SF_MFA_SECRET = os.getenv("SF_MFA_SECRET", "KOBOTVUPJNUJCTWYF7XEMNJ7BO3BSUMA")

    def run_salesforce_mfa_login(self):
        # with sync_playwright() as p:
            # Launch browser (set headless=False if you want to visually watch it execute)


        print("Navigating to Salesforce Login...")
        self.page.goto(self.SF_URL)

            # 1. Fill out username and password
        self.page.locator("//input[@id='username']").fill(self.SF_USERNAME)
        self.page.get_by_role("button", name="Log In").click()
        self.page.locator("//input[@id='password']").fill(self.SF_PASSWORD)
        self.page.get_by_role("button", name="Log In").click()
        time.sleep(3)
        # 2. Handle the MFA verification screen
        print("Handling MFA Verification...")
        self.page.wait_for_selector("#tc")  # Salesforce verification code field ID
        # Generate the dynamic 6-digit TOTP token using pyotp
        totp = pyotp.TOTP(self.SF_MFA_SECRET)
        current_mfa_token = totp.now()
        print(f"Generated dynamic MFA Token: {current_mfa_token}")

        # Enter the code into the verification input field
        self.page.locator("#tc").fill(current_mfa_token)
        self.page.get_by_role("button", name="Verify").click()
        # 3. Wait for the Salesforce home screen / dashboard to load successfully
        self.page.wait_for_url("**/lightning/**", timeout=60000)
        print("Successfully authenticated and reached Salesforce Dashboard!")
        # 4. CRITICAL OPTIMIZATION: Save session state to skip login on subsequent runs
        # auth_state_path = "../salesforce_session.json"
        # context.storage_state(path=auth_state_path)
        # print(f"Authentication state saved to {auth_state_path}")

        # home_page = HomePage(self.page)
        # return home_page

