import time
from pages.registration_page import RegistrationPage


def test_registration_password_maximum(driver):
    registration_page = RegistrationPage(driver)

    registration_page.open()

    registration_page.enter_name("Abdi Kumela")

    # Use a unique email every run to prevent duplicate key errors
    unique_email = f"abdi{int(time.time())}@gmail.com"
    registration_page.enter_email(unique_email)

    # 32 characters password
    registration_page.enter_password("12345678901234567890123456789012")

    registration_page.click_create_account()

    assert registration_page.is_success_message_displayed()

    print(
        "REG-08 - REGISTER WITH PASSWORD AT MAXIMUM LENGTH PASSED"
    )