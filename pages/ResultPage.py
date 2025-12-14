from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ResultPage:

    single_result_item = (By.CSS_SELECTOR, ".product-card.need-watch.watched.gtm-watched")

    def __init__(self, driver):
        self.driver = driver

    def wait_for_results_to_load(self, timeout: int = 10):
        wait = WebDriverWait(self.driver, timeout)
        wait.until(
            EC.presence_of_all_elements_located(self.single_result_item)
        )


    def add_books(self):
        add_buttons = self.driver.find_elements(By.CSS_SELECTOR, '._btn.btn-tocart.buy-link')
        counter = 0
        for btn in add_buttons:
            btn.click()
            counter += 1
        return counter
    
    def add_one_book(self):
        add_button = self.driver.find_element(By.CSS_SELECTOR, '._btn.btn-tocart.buy-link')
        add_button.click()

    def add_to_fav(self):
        add_to_fav_btn = self.driver.find_element(By.CSS_SELECTOR, "a[data-id_book='864338']")
        add_to_fav_btn.click()


