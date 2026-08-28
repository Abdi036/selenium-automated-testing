from pages.login_page import LoginPage


def test_login_with_valid_credentials(driver):

    login_page = LoginPage(driver)

    login_page.open()

    login_page.enter_email("abdikumela0701@gmail.com")

    login_page.enter_password("pass12345")

    login_page.click_submit()

    login_page.wait_for_dashboard()

    assert driver.current_url == "http://localhost:3000/dashboard"

    print(
        "SCENARIO 1 - LOGIN WITH VALID CREDENTIALS PASSED"
    )