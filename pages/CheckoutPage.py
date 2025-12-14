from selenium.webdriver.common.by import By

class CheckoutPage:
    number_field = (By.CSS_SELECTOR, ".vti__input")
    name_field = (By.XPATH, "//input[@placeholder='Имя']")
    last_name_field = (By.XPATH, "//input[@placeholder='Фамилия']")
    email_field = (By.XPATH, "//input[@placeholder='Email']")
    order_btn = (By.CSS_SELECTOR, ".base-button.set-min-width.base-button--theme-red.base-button--noselect.no-active-effect.no-hover-effect.cart-total__desktop-checkout-btn.margin-set.padding-set")
    error_label = (By.CSS_SELECTOR, ".error-notify")

    payment_btn = (By.CSS_SELECTOR, ".vti__input")

    def __init__(self, driver):
        self.driver = driver

    def full_fields(self, number, name, last_name, email):
        self.driver.find_element(*self.number_field).send_keys(number)
        self.driver.find_element(*self.name_field).send_keys(name)
        self.driver.find_element(*self.last_name_field).send_keys(last_name)
        self.driver.find_element(*self.email_field).send_keys(email)
    
    def choose_payment(self):
         self.driver.find_element(*self.payment_btn).click()

    def order(self):
        self.driver.find_element(*self.order_btn).click()
    
    def get_error(self):
        return self.driver.find_element(*self.error_label).text

