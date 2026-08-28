from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class PricingPage:
    URL = "http://localhost:3000/pricing"

    # Exact locator targeting the button inside your specific tier container ID
    FIRST_TIER_BUTTON = (By.CSS_SELECTOR, "#tier-69c5150a9524b459aef2b6cb button[type='button']")
    CHAPA_PAYMENT_BTN = (By.ID, "chapa-payment")
    CONFIRM_BUTTON = (By.ID, "confirm")
    CANCEL_BUTTON = (By.ID, "cancel")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def select_first_tier(self):
        """Clicks the button inside the specified tier container."""
        tier_btn = self.wait.until(
            EC.element_to_be_clickable(self.FIRST_TIER_BUTTON)
        )
        tier_btn.click()

    def select_chapa_payment(self):
        """Clicks the Chapa payment method button in the popup."""
        chapa_btn = self.wait.until(
            EC.element_to_be_clickable(self.CHAPA_PAYMENT_BTN)
        )
        chapa_btn.click()

    def confirm_payment(self):
        """Clicks confirm payment on the confirmation modal."""
        confirm_btn = self.wait.until(
            EC.element_to_be_clickable(self.CONFIRM_BUTTON)
        )
        confirm_btn.click()