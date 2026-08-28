from pages.login_page import LoginPage


def test_login_with_invalid_password(driver):

    login_page = LoginPage(driver)

    login_page.open()

    login_page.enter_email("abdikumela0701@gmail.com")

    login_page.enter_password("WrongPassword123!")

    login_page.click_submit()

    # Invalid password should keep user on login page
    assert driver.current_url == "http://localhost:3000/login"

    print(
        "SCENARIO 2 - LOGIN WITH INVALID PASSWORD PASSED"
    )