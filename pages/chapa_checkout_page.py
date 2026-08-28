from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ChapaCheckoutPage:
    PHONE_INPUT = (By.ID, "test-number")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 25)

    def fill_test_phone_number(self, phone_number):
        phone_field = self.wait.until(
            EC.visibility_of_element_located(self.PHONE_INPUT)
        )
        phone_field.clear()
        phone_field.send_keys(phone_number)

    def pay_using_test_mode(self):
        submit_btn = self.wait.until(
            EC.element_to_be_clickable(self.SUBMIT_BUTTON)
        )
        submit_btn.click()