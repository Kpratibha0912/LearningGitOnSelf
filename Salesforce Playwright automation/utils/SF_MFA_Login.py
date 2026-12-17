import os
import time

import pyotp
import pytest
from playwright.sync_api import sync_playwright

# Load your credentials from environment variables or define them securely
SF_URL = "https://login.salesforce.com"
SF_USERNAME = os.getenv("SF_USERNAME", "pratibha.k0912@agentforce.com")
SF_PASSWORD = os.getenv("SF_PASSWORD", "Pratz@0912")
# This is the secret key grabbed from Salesforce MFA setup
SF_MFA_SECRET = os.getenv("SF_MFA_SECRET", "KOBOTVUPJNUJCTWYF7XEMNJ7BO3BSUMA")

# @pytest.fixture(scope="session")
def run_salesforce_mfa_login():
    with sync_playwright() as p:
        # Launch browser (set headless=False if you want to visually watch it execute)
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        print("Navigating to Salesforce Login...")
        page.goto(SF_URL)

        # 1. Fill out username and password
        page.get_by_label("Username").fill(SF_USERNAME)
        page.get_by_role("button", name="Log In").click()
        page.get_by_label("Password").fill(SF_PASSWORD)
        page.get_by_role("button", name="Log In").click()
        time.sleep(3)
        # 2. Handle the MFA verification screen
        print("Handling MFA Verification...")
        page.wait_for_selector("#tc")  # Salesforce verification code field ID

        # Generate the dynamic 6-digit TOTP token using pyotp
        totp = pyotp.TOTP(SF_MFA_SECRET)
        current_mfa_token = totp.now()
        print(f"Generated dynamic MFA Token: {current_mfa_token}")

        # Enter the code into the verification input field
        page.locator("#tc").fill(current_mfa_token)
        page.get_by_role("button", name="Verify").click()

        # 3. Wait for the Salesforce home screen / dashboard to load successfully
        page.wait_for_url("**/lightning/**", timeout=60000)
        print("Successfully authenticated and reached Salesforce Dashboard!")

        # 4. CRITICAL OPTIMIZATION: Save session state to skip login on subsequent runs
        auth_state_path = "../salesforce_session.json"
        context.storage_state(path=auth_state_path)
        print(f"Authentication state saved to {auth_state_path}")

        browser.close()


if __name__ == "__main__":
    run_salesforce_mfa_login()
