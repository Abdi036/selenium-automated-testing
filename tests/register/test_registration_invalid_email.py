from pages.registration_page import RegistrationPage


def test_registration_invalid_email(driver):

    registration_page = RegistrationPage(driver)

    registration_page.open()

    registration_page.enter_name("Abdi Kumela")

    registration_page.enter_email("sample-invalid-email")

    registration_page.enter_password("pass12345")

    registration_page.click_create_account()

    # Fixed method name from is_success_message_present to is_success_message_displayed
    assert not registration_page.is_success_message_displayed()

    print(
        "REG-03 - REGISTER WITH INVALID EMAIL FORMAT PASSED"
    )