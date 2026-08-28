from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.profile_page import ProfilePage

def test_update_profile_name(driver):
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

    # Step 3: Click profile on the sidebar
    dashboard_page = DashboardPage(driver)
    dashboard_page.click_profile()

    # Step 4: Verify redirection to Profile page
    WebDriverWait(driver, 10).until(
        EC.url_contains("/profile")
    )
    assert "profile" in driver.current_url

    # Step 5: Update name input to "Abdi Kumela Lema" and submit
    profile_page = ProfilePage(driver)
    profile_page.update_name("Abdi Kumela Lema")
    profile_page.click_submit()

    # Step 6: Verify the name field value updated successfully
    updated_name_value = WebDriverWait(driver, 10).until(
        lambda d: d.find_element(*ProfilePage.NAME_INPUT).get_attribute("value")
    )
    assert updated_name_value == "Abdi Kumela Lema"

    print("PROFILE-01 - UPDATE PROFILE NAME COMPLETED SUCCESSFULLY")