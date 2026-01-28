from automation.utils.driver_setup import get_driver
from automation.pages.registration_page import RegistrationPage


def test_positive_registration():
    driver = get_driver()
    page = RegistrationPage(driver)

    page.open()

    page.enter_firstname("John")
    page.enter_lastname("Doe")
    page.enter_email("john@gmail.com")
    page.enter_phone("+11234567890")
    page.select_gender()
    page.enter_password("Password1")
    page.enter_confirm_password("Password1")
    page.accept_terms()

    page.click_submit()

    success_message = page.get_success_message()
    assert "Registration Successful" in success_message

    driver.save_screenshot("automation/screenshots/success-state.png")
    driver.quit()
