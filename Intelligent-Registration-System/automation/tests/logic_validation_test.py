from automation.utils.driver_setup import get_driver
from automation.pages.registration_page import RegistrationPage


def test_password_mismatch():
    driver = get_driver()
    page = RegistrationPage(driver)

    page.open()

    page.enter_password("Password1")
    page.enter_confirm_password("WrongPass")

    confirm_field = driver.find_element("id", "confirmPassword")
    assert confirm_field.get_attribute("value") == "WrongPass"

    driver.save_screenshot("automation/screenshots/password-mismatch.png")
    driver.quit()


def test_submit_disabled_initially():
    driver = get_driver()
    page = RegistrationPage(driver)

    page.open()

    submit_btn = driver.find_element("id", "submitBtn")
    assert submit_btn.is_enabled() is False

    driver.quit()
