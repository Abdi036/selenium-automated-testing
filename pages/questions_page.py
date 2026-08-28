from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

class QuestionsPage:
    URL = "http://localhost:3000/questions"

    # Exact locators provided
    ROLE_INPUT = (By.ID, "role")
    EXPERIENCE_INPUT = (By.ID, "experience")
    INTERVIEW_TYPE_SELECT = (By.ID, "interviewType")
    QUESTION_COUNT_INPUT = (By.ID, "questionCount")
    TOPICS_INPUT = (By.ID, "topics")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def open(self):
        self.driver.get(self.URL)

    def set_role(self, role):
        el = self.wait.until(EC.visibility_of_element_located(self.ROLE_INPUT))
        el.clear()
        el.send_keys(role)

    def set_experience(self, years):
        el = self.wait.until(EC.visibility_of_element_located(self.EXPERIENCE_INPUT))
        el.clear()
        el.send_keys(str(years))

    def set_interview_type(self, interview_type):
        select_element = self.wait.until(EC.visibility_of_element_located(self.INTERVIEW_TYPE_SELECT))
        dropdown = Select(select_element)
        dropdown.select_by_value(interview_type)

    def set_question_count(self, count):
        el = self.wait.until(EC.visibility_of_element_located(self.QUESTION_COUNT_INPUT))
        el.clear()
        el.send_keys(str(count))

    def set_topics(self, topics):
        el = self.wait.until(EC.visibility_of_element_located(self.TOPICS_INPUT))
        el.clear()
        el.send_keys(topics)

    def click_generate(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.SUBMIT_BUTTON))
        btn.click()