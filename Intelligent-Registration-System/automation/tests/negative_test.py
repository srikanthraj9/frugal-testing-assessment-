from automation.utils.driver_setup import get_driver
from automation.pages.registration_page import RegistrationPage


def test_negative_registration():
    driver = get_driver()
    page = RegistrationPage(driver)

    page.open()

    # Fill form but skip Last Name
    page.enter_firstname("John")
    page.enter_email("john@gmail.com")
    page.enter_phone("+11234567890")
    page.select_gender()
    page.enter_password("Password1")
    page.enter_confirm_password("Password1")
    page.accept_terms()

    # Check submit button is disabled
    submit_btn = driver.find_element("id", "submitBtn")
    assert submit_btn.is_enabled() is False

    # Check Last Name field is invalid
    last_name_field = driver.find_element("id", "lastName")
    assert "invalid" in last_name_field.get_attribute("class")

    driver.save_screenshot("automation/screenshots/error-state.png")
    driver.quit()
