from pages.login_page import LoginPage


def test_login_with_unregistered_email(driver):

    login_page = LoginPage(driver)

    login_page.open()

    login_page.enter_email("hopekumela@gmail.com")

    login_page.enter_password("pass12345")

    login_page.click_submit()

    # Unregistered email should keep user on login page
    assert driver.current_url == "http://localhost:3000/login"

    print(
        "SCENARIO 3 - LOGIN WITH UNREGISTERED EMAIL PASSED"
    )