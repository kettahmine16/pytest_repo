from selenium.webdriver.common.by import By

class CartPage:

    def __init__(self, driver):
        self.driver = driver

    def go_to_cart(self):
        self.driver.get("https://www.labirint.ru/cart/")

    def get_count(self):
        txt = self.driver.find_element(By.ID, 'basket-default-prod-count2').text
        number_str = txt.split()[0]
        return int(number_str)
    
    def get_order(self):

        all_buttons = self.driver.find_elements(By.CLASS_NAME, "basket-checkout-btn")

        if len(all_buttons) > 1:
            target_button = all_buttons[1]
            target_button.click()
        else:
            all_buttons[0].click()

    def clear_cart(self):
        clear_btn = self.driver.find_element(By.XPATH, "//span[normalize-space(.)='Очистить корзину']")
        clear_btn.click()
    
    def empty_cart(self):
         return self.driver.find_element(By.XPATH, "//span[text()='Ваша корзина пуста. Почему?']").text

