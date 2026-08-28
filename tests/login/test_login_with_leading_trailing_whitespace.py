from pages.login_page import LoginPage


def test_login_with_leading_trailing_whitespace(driver):

    login_page = LoginPage(driver)

    login_page.open()

    # Valid email with leading and trailing whitespace
    login_page.enter_email("  abdikumela0701@gmail.com  ")

    # Valid password
    login_page.enter_password("pass12345")

    login_page.click_submit()

    # Application should trim whitespace and navigate to dashboard
    login_page.wait_for_dashboard()

    assert driver.current_url == "http://localhost:3000/dashboard"

    print(
        "SCENARIO 10 - LOGIN WITH LEADING/TRAILING WHITESPACE PASSED"
    )