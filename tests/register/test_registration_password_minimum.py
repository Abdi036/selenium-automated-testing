import time
from pages.registration_page import RegistrationPage


def test_registration_password_minimum(driver):
    registration_page = RegistrationPage(driver)

    registration_page.open()

    registration_page.enter_name("Abdi Kumela")

    # Generate a unique email every run so it never duplicates
    unique_email = f"abdi{int(time.time())}@gmail.com"
    registration_page.enter_email(unique_email)

    registration_page.enter_password("pass12345")

    registration_page.click_create_account()

    assert registration_page.is_success_message_displayed()

    print(
        "REG-06 - REGISTER WITH PASSWORD AT MINIMUM LENGTH PASSED"
    )