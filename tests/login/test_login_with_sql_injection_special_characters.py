from pages.login_page import LoginPage


def test_login_with_sql_injection_special_characters(driver):

    login_page = LoginPage(driver)

    login_page.open()

    # SQL injection-style input
    login_page.enter_email("' OR '1'='1")

    # Special characters / invalid password
    login_page.enter_password("' OR '1'='1")

    login_page.click_submit()

    # Authentication should fail
    assert driver.current_url == "http://localhost:3000/login"

    print(
        "SCENARIO 11 - LOGIN WITH SQL INJECTION/SPECIAL CHARACTERS PASSED"
    )