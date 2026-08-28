from pages.registration_page import RegistrationPage


def test_registration_empty_fields(driver):

    registration_page = RegistrationPage(driver)

    registration_page.open()

    # Leave name, email and password empty

    registration_page.click_create_account()

    # Fixed method name from is_success_message_present to is_success_message_displayed
    assert not registration_page.is_success_message_displayed()

    print(
        "REG-04 - REGISTER WITH ALL REQUIRED FIELDS EMPTY PASSED"
    )