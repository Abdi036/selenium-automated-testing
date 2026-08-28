from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class RegistrationPage:

    URL = "http://localhost:3000/register"

    NAME_INPUT = (By.NAME, "name")
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")

    SUCCESS_MESSAGE = (By.ID, "success-message")

    def __init__(self, driver):

        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self):

        self.driver.get(self.URL)

    def enter_name(self, name):

        name_input = self.wait.until(
            EC.visibility_of_element_located(
                self.NAME_INPUT
            )
        )

        name_input.clear()
        name_input.send_keys(name)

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

    def click_create_account(self):

        submit_button = self.wait.until(
            EC.element_to_be_clickable(
                self.SUBMIT_BUTTON
            )
        )

        submit_button.click()

    def wait_for_success_message(self):

        return self.wait.until(
            EC.visibility_of_element_located(
                self.SUCCESS_MESSAGE
            )
        )

    def is_success_message_displayed(self):
        """Checks if the success message is displayed, and prints page errors if missing."""
        try:
            return self.wait.until(
                EC.visibility_of_element_located(self.SUCCESS_MESSAGE)
            ).is_displayed()
        except Exception:
            # Check if any error notification or toast appeared on screen
            try:
                toast_error = self.driver.find_elements(By.CSS_SELECTOR, "[data-sonner-toast] [data-type='error']")
                for el in toast_error:
                    print(f"\n[DEBUG ERROR TOAST]: {el.text}")
            except Exception:
                pass
            return False

    # def is_success_message_displayed(self):
    #     """Checks immediately if the success message is present without waiting."""
    #     try:
    #         # find_elements (plural) returns an empty list [] immediately 
    #         # instead of throwing a TimeoutException if the element isn't found.
    #         elements = self.driver.find_elements(*self.SUCCESS_MESSAGE)
    #         if len(elements) > 0:
    #             return elements[0].is_displayed()
    #         return False
    #     except Exception:
    #         return False