from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ProfilePage:
    URL = "http://localhost:3000/profile"

    # Exact locators provided
    NAME_INPUT = (By.ID, "name")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def open(self):
        self.driver.get(self.URL)

    def update_name(self, new_name):
        """Clears and fills the name input field."""
        name_field = self.wait.until(
            EC.visibility_of_element_located(self.NAME_INPUT)
        )
        name_field.clear()
        name_field.send_keys(new_name)

    def click_submit(self):
        """Clicks the profile form submit button."""
        submit_btn = self.wait.until(
            EC.element_to_be_clickable(self.SUBMIT_BUTTON)
        )
        submit_btn.click()