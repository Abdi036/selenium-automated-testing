from pages.login_page import LoginPage


def test_login_with_invalid_email_format(driver):

    login_page = LoginPage(driver)

    login_page.open()

    login_page.enter_email("sample-invalid-email")

    login_page.enter_password("pass12345")

    login_page.click_submit()

    # Invalid email format should not allow login
    assert driver.current_url == "http://localhost:3000/login"

    print(
        "SCENARIO 8 - LOGIN WITH INVALID EMAIL FORMAT PASSED"
    )