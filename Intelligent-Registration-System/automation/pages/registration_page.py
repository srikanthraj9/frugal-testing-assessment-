from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class RegistrationPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.url = "file:///C:/Users/91807/Desktop/Frugaltesting/Intelligent-Registration-System/frontend/index.html"

    # Locators
    first_name = (By.ID, "firstName")
    last_name = (By.ID, "lastName")
    email = (By.ID, "email")
    phone = (By.ID, "phone")
    male_radio = (By.XPATH, "//input[@value='Male']")
    password = (By.ID, "password")
    confirm_password = (By.ID, "confirmPassword")
    terms = (By.ID, "terms")
    submit_btn = (By.ID, "submitBtn")
    success_msg = (By.ID, "successMsg")

    # Page Actions
    def open(self):
        self.driver.get(self.url)

    def type(self, locator, value):
        self.wait.until(EC.visibility_of_element_located(locator)).clear()
        self.wait.until(EC.visibility_of_element_located(locator)).send_keys(value)

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def enter_firstname(self, value):
        self.type(self.first_name, value)

    def enter_lastname(self, value):
        self.type(self.last_name, value)

    def enter_email(self, value):
        self.type(self.email, value)

    def enter_phone(self, value):
        self.type(self.phone, value)

    def enter_password(self, value):
        self.type(self.password, value)

    def enter_confirm_password(self, value):
        self.type(self.confirm_password, value)

    def select_gender(self):
        self.click(self.male_radio)

    def accept_terms(self):
        self.click(self.terms)

    def click_submit(self):
        self.click(self.submit_btn)

    def get_success_message(self):
        return self.wait.until(EC.visibility_of_element_located(self.success_msg)).text
