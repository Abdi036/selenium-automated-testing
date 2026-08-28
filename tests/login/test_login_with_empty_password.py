from pages.login_page import LoginPage


def test_login_with_empty_password(driver):

    login_page = LoginPage(driver)

    login_page.open()

    login_page.enter_email("abdikumela0701@gmail.com")

    # Leave password empty

    login_page.click_submit()

    # Login should fail
    assert driver.current_url == "http://localhost:3000/login"

    print(
        "SCENARIO 6 - LOGIN WITH EMPTY PASSWORD PASSED"
    )