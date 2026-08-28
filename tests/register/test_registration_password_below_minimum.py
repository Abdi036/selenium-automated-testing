from pages.registration_page import RegistrationPage


def test_registration_password_below_minimum(driver):

    registration_page = RegistrationPage(driver)

    registration_page.open()

    registration_page.enter_name("Abdi Kumela")

    registration_page.enter_email("abdikumela@gmail.com")

    registration_page.enter_password("12345")

    registration_page.click_create_account()

    # Fixed method name from is_success_message_present to is_success_message_displayed
    assert not registration_page.is_success_message_displayed()

    print(
        "REG-05 - REGISTER WITH PASSWORD BELOW MINIMUM PASSED"
    )