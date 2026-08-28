from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.questions_page import QuestionsPage

def test_custom_question_generation(driver):
    # Step 1: Log in with valid credentials
    login_page = LoginPage(driver)
    login_page.open()
    login_page.enter_email("abdikumela0701@gmail.com")
    login_page.enter_password("pass12345")
    login_page.click_submit()

    # Step 2: Verify redirection to Dashboard
    WebDriverWait(driver, 15).until(
        EC.url_contains("/dashboard")
    )
    assert "dashboard" in driver.current_url

    # Step 3: Click Questions in the sidebar
    dashboard_page = DashboardPage(driver)
    dashboard_page.click_questions()

    # Verify redirection to Questions form page
    WebDriverWait(driver, 10).until(
        EC.url_contains("/questions")
    )
    assert "questions" in driver.current_url

    # Step 4: Fill out the form using the required test data
    questions_page = QuestionsPage(driver)
    questions_page.set_role("QA Engineer")
    questions_page.set_experience(1)
    questions_page.set_interview_type("Mixed")  # Matches value="Mixed"
    questions_page.set_question_count(3)
    questions_page.set_topics("Testing strategies,Test Automation,API Testing,TestPlanning")

    # Step 5: Click Generate Custom Interview
    questions_page.click_generate()

    # Step 6: Verify the moment the URL changes away from /questions (indicating generation is complete)
    WebDriverWait(driver, 30).until(
        lambda d: "/questions" not in d.current_url
    )
    assert "/questions" not in driver.current_url

    print("AI-01 - CUSTOM QUESTION GENERATION FLOW COMPLETED SUCCESSFULLY")