import time
from pages.registration_page import RegistrationPage


def test_registration_password_above_maximum(driver):

    registration_page = RegistrationPage(driver)

    registration_page.open()

    registration_page.enter_name("Abdi Kumela")

    # Use a unique email to avoid duplicate key errors
    unique_email = f"abdi{int(time.time())}@gmail.com"
    registration_page.enter_email(unique_email)

    # 33 characters (above the 32 max limit)
    registration_page.enter_password(
        "123456789012345678901234567890123"
    )

    registration_page.click_create_account()

    # Fixed method name from is_success_message_present to is_success_message_displayed
    assert not registration_page.is_success_message_displayed()

    print(
        "REG-09 - REGISTER WITH PASSWORD ABOVE MAXIMUM PASSED"
    )