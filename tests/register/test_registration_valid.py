from pages.registration_page import RegistrationPage


def test_registration_valid(driver):

    registration_page = RegistrationPage(driver)

    registration_page.open()

    registration_page.enter_name("Abdi Kumela")

    registration_page.enter_email("hopekumela036@gmail.com")

    registration_page.enter_password("pass12345")

    registration_page.click_create_account()

    # Successful registration should display the email verification card
    assert registration_page.is_success_message_displayed()

    print(
        "REG-01 - REGISTER WITH VALID INFORMATION PASSED"
    )