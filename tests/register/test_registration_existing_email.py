from pages.registration_page import RegistrationPage


def test_registration_existing_email(driver):

    registration_page = RegistrationPage(driver)

    registration_page.open()

    registration_page.enter_name("Abdi Kumela")

    registration_page.enter_email("abdikumela0701@gmail.com")

    registration_page.enter_password("pass12345")

    registration_page.click_create_account()

    # Registration should NOT display the success card
    assert not registration_page.is_success_message_displayed()

    print(
        "REG-02 - REGISTER WITH ALREADY REGISTERED EMAIL PASSED"
    )
