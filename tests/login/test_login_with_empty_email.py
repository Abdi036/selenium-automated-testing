from pages.login_page import LoginPage


def test_login_with_empty_email(driver):

    login_page = LoginPage(driver)

    login_page.open()

    # Leave email empty

    login_page.enter_password("pass12345")

    login_page.click_submit()

    # Login should fail
    assert driver.current_url == "http://localhost:3000/login"

    print(
        "SCENARIO 5 - LOGIN WITH EMPTY EMAIL PASSED"
    )