from pages.login_page import LoginPage


def test_login_with_both_fields_empty(driver):

    login_page = LoginPage(driver)

    login_page.open()

    # Leave both fields empty

    login_page.click_submit()

    # Login should fail
    assert driver.current_url == "http://localhost:3000/login"

    print(
        "SCENARIO 7 - LOGIN WITH BOTH FIELDS EMPTY PASSED"
    )