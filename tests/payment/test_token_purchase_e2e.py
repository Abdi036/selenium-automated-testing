from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages import login_page
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.pricing_page import PricingPage
from pages.chapa_checkout_page import ChapaCheckoutPage

def test_chapa_token_purchase_flow(driver):
    # Step 1: Open Home Page and click Navbar Login
    driver.get("http://localhost:3000/")
    
    navbar_login_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "navbar-login"))
    )
    navbar_login_btn.click()

    # Verify redirected to login page
    WebDriverWait(driver, 10).until(EC.url_contains("/login"))
    assert "login" in driver.current_url

    # Step 2: Log in with credentials
    login_page = LoginPage(driver)
    login_page.enter_email("abdikumela0701@gmail.com")
    login_page.enter_password("pass12345")
    login_page.click_submit()

    # Step 3: Wait for redirect to Dashboard
    WebDriverWait(driver, 15).until(
        EC.url_contains("/dashboard")
    )
    assert "dashboard" in driver.current_url

    # Step 4: Click token counter to navigate to Pricing
    dashboard_page = DashboardPage(driver)
    dashboard_page.go_to_pricing()

    # Verify redirected to Pricing page
    WebDriverWait(driver, 10).until(
        EC.url_contains("/pricing")
    )
    assert "pricing" in driver.current_url

    # Step 5: Select first pricing tier and choose Chapa payment
    pricing_page = PricingPage(driver)
    pricing_page.select_first_tier()
    pricing_page.select_chapa_payment()
    
    # Step 6: Click Confirm Payment on modal
    pricing_page.confirm_payment()

    # Step 7: Verify redirection to Chapa checkout page
    WebDriverWait(driver, 20).until(
        EC.url_contains("checkout.chapa.co")
    )
    assert "checkout.chapa.co" in driver.current_url

    # Step 8: Fill test phone number and submit payment
    chapa_page = ChapaCheckoutPage(driver)
    chapa_page.fill_test_phone_number("0900123456")
    chapa_page.pay_using_test_mode()

    # Step 9: Verify redirect back to local pricing page
    WebDriverWait(driver, 20).until(
        EC.url_contains("http://localhost:3000/pricing")
    )
    assert "http://localhost:3000/pricing" in driver.current_url

    print("PAY-E2E-01 - CHAPA TOKEN PURCHASE FLOW COMPLETED SUCCESSFULLY")