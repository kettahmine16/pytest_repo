from selenium.webdriver.common.by import By

class FavPage:

    favs = (By.CSS_SELECTOR, ".cabinet-menu__counter")

    def __init__(self, driver):
        self.driver = driver

    def get_to_fav(self):
        fav_btn_locator = self.driver.find_element(By.CSS_SELECTOR, '.b-header-b-personal-e-link.top-link-main.top-link-main_putorder.have-dropdown-touchlink')
        fav_btn_locator.click()


    def count_favs(self):
        return self.driver.find_element(*self.favs).text