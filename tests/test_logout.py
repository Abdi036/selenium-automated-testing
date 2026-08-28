from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

def test_user_logout(driver):
    # Step 1: Log in with valid credentials
    login_page = LoginPage(driver)
    login_page.open()
    login_page.enter_email("abdikumela0701@gmail.com")
    login_page.enter_password("pass12345")
    login_page.click_submit()

    # Step 2: Verify successful redirection to Dashboard
    WebDriverWait(driver, 15).until(
        EC.url_contains("/dashboard")
    )
    assert "dashboard" in driver.current_url

    # Step 3: Locate sidebar logout button and click it
    dashboard_page = DashboardPage(driver)
    dashboard_page.click_logout()

    # Step 4: Verify redirection back to the login page
    WebDriverWait(driver, 10).until(
        EC.url_contains("/login")
    )
    assert "login" in driver.current_url

    print("AUTH-02 - LOGOUT FLOW COMPLETED SUCCESSFULLY")