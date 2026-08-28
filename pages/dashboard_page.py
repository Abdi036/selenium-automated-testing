from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class DashboardPage:
    URL = "http://localhost:3000/dashboard"
    
    TOKEN_COUNTER = (By.CSS_SELECTOR, "[aria-label='Go to pricing']")
    LOGOUT_BUTTON = (By.CSS_SELECTOR, "[aria-label='Logout']")
    PROFILE_LINK = (By.CSS_SELECTOR, "a[href='/profile'], [href*='profile']")
    QUESTIONS_LINK = (By.CSS_SELECTOR, "[aria-label='Questions']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def go_to_pricing(self):
        token_element = self.wait.until(
            EC.element_to_be_clickable(self.TOKEN_COUNTER)
        )
        token_element.click()

    def click_logout(self):
        logout_btn = self.wait.until(
            EC.element_to_be_clickable(self.LOGOUT_BUTTON)
        )
        logout_btn.click()

    def click_profile(self):
        profile_btn = self.wait.until(
            EC.element_to_be_clickable(self.PROFILE_LINK)
        )
        profile_btn.click()

    def click_questions(self):
        """Clicks the questions link in the sidebar."""
        questions_btn = self.wait.until(
            EC.element_to_be_clickable(self.QUESTIONS_LINK)
        )
        questions_btn.click()