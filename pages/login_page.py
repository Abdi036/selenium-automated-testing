from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:

    URL = "http://localhost:3000/login"

    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")

    def __init__(self, driver):

        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):

        self.driver.get(self.URL)

    def enter_email(self, email):

        email_input = self.wait.until(
            EC.visibility_of_element_located(
                self.EMAIL_INPUT
            )
        )

        email_input.clear()
        email_input.send_keys(email)

    def enter_password(self, password):

        password_input = self.wait.until(
            EC.visibility_of_element_located(
                self.PASSWORD_INPUT
            )
        )

        password_input.clear()
        password_input.send_keys(password)

    def click_submit(self):

        submit_button = self.wait.until(
            EC.element_to_be_clickable(
                self.SUBMIT_BUTTON
            )
        )

        submit_button.click()

    def wait_for_dashboard(self):

        self.wait.until(
            EC.url_to_be("http://localhost:3000/dashboard")
        )