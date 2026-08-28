from pages.registration_page import RegistrationPage


def test_registration_empty_password(driver):
    registration_page = RegistrationPage(driver)

    registration_page.open()

    registration_page.enter_name("Abdi Kumela")

    # Use a unique email to avoid any potential conflicts
    unique_email = f"abdikumela@gmail.com"
    registration_page.enter_email(unique_email)

    # Leave password empty

    registration_page.click_create_account()

    # Fixed method name from is_success_message_present to is_success_message_displayed
    assert not registration_page.is_success_message_displayed()

    print(
        "REG-10 - REGISTER WITH EMPTY PASSWORD PASSED"
    )