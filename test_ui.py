
import pytest
import allure
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
import json
import os

from pages.MainPage import MainPage
from pages.ResultPage import ResultPage
from pages.CartPage import CartPage
from pages.CheckoutPage import CheckoutPage
from pages.FavouritesPage import FavPage


@pytest.fixture(scope="session")
def config():
    config_path = os.path.join(os.path.dirname(__file__),
                                    'config.json')
    
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        pytest.fail

@pytest.fixture
def test_user_data(config):
    return config["user_data"]

@pytest.fixture
def driver():
    manager = ChromeDriverManager()
    service = ChromeService(manager.install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    driver.get("https://www.labirint.ru/")
    driver.implicitly_wait(10)
    yield driver
    driver.quit()

@allure.severity("P1")
@allure.feature("Поиск")
@allure.story("Поиск товаров")
@allure.title("Тест поиска на главной странице Лабиринта")
@allure.description("Тест включает в себя поиск на главной странице Лабиринта и проверяет," \
"что кол-во найденных результатов по запросу больше нуля.")
@pytest.mark.ui
@pytest.mark.positive
def test_search():
    
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    
    main_page = MainPage(driver)
    result_page = ResultPage(driver)

    with allure.step("Принятие куки и поиск"):
        main_page.set_cookie_policy()
        main_page.search('Python')

    with allure.step("Ожидание результатов поиска"):
        result_page.wait_for_results_to_load(timeout=15)

    with allure.step("Обозначение наличия товаров на странице для теста"):
        found_items = driver.find_elements(*result_page.single_result_item)

    with allure.step("Проверка что товаров в результате больше 0"):
        assert len(found_items) > 0

@allure.severity("P1")
@allure.feature("Корзина")
@allure.story("Добавление в корзину")
@allure.title("Добавление товаров в корзину")
@allure.description("Тест включает в себя поиск и добавление товаров в корзину, а затем" \
"проверку добавленного кол-ва товара с фактическим в корзине.")
@pytest.mark.ui
@pytest.mark.positive
def test_add_to_cart():
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    
    main_page = MainPage(driver)
    result_page = ResultPage(driver)
    cart_page = CartPage(driver)

    with allure.step("Принятие куки и поиск"):
        main_page.set_cookie_policy()
        main_page.search('Python')

    with allure.step("Добавление товаров в корзину и фиксация счётчика в Корзине"):
        to_be = result_page.add_books()
        cart_page.go_to_cart()
        as_is = cart_page.get_count()
    
    with allure.step("Проверка что добавленные равны фактическому кол-ву в Корзине"):
        assert as_is == to_be

@allure.severity("P2")
@allure.feature("Оформление заказа")
@allure.story("Оформление заказа")
@allure.title("Тест на оформление заказа без заполненного адреса")
@allure.description("Тест включает в себя оформление заказа вплоть до последней стадии," \
"за исключением добавления адреса, что должно вызывать ошибку. Тест проверяет наличие этой самой ошибки.")
@pytest.mark.ui
@pytest.mark.negative
def test_full_order_without_address(driver, test_user_data):
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    
    main_page = MainPage(driver)
    result_page = ResultPage(driver)
    cart_page = CartPage(driver)
    checkout_page = CheckoutPage(driver)

    with allure.step("Принятие куки и поиск"):
        main_page.set_cookie_policy()
        main_page.search('Python')

    with allure.step("Добавление одной книги в Корзину"):
         result_page.add_one_book()

    with allure.step("Переход в Корзину и оформление заказа"):
        cart_page.go_to_cart()
        cart_page.get_order()

    number = test_user_data["number"]
    name = test_user_data["name"]
    last_name = test_user_data["last_name"]
    email = test_user_data["email"]

    with allure.step("Заполнение полей, выбор способа оплаты и оформление заказа"):
        checkout_page.full_fields(number, name, last_name, email)
        checkout_page.choose_payment()
        checkout_page.order()

    expected_result = "Укажите, куда привезти заказ"
    actual_result = checkout_page.get_error()

    with allure.step("Проверка на возникновение ошибки"):
        assert expected_result == actual_result

@allure.severity("P3")
@allure.feature("Корзина")
@allure.story("Очищение Корзины")
@allure.title("Тест на очищение Корзины")
@allure.description("Тест включает в себя добавление товаров в корзину,"
"и последующее её очищение. тест проверяет что Корзина в итоге пуста.")
@pytest.mark.ui
@pytest.mark.positive
def test_clear_cart():
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    
    main_page = MainPage(driver)
    result_page = ResultPage(driver)
    cart_page = CartPage(driver)

    with allure.step("Принятие куки и поиск"):
        main_page.set_cookie_policy()
        main_page.search('Python')

    with allure.step("Добавление одной книги"):
        result_page.add_one_book()

    with allure.step("Открытие Корзины и нажатие на кнопку 'Очистить корзину'"):
        cart_page.go_to_cart()
        cart_page.clear_cart()

    expected_result = "ВАША КОРЗИНА ПУСТА. ПОЧЕМУ?"
    actual_result = cart_page.empty_cart()

    with allure.step("Корзина была очищена"):
        assert expected_result == actual_result

@allure.severity("P3")
@allure.feature("Избранное")
@allure.story("Добавление в Избранное")
@allure.title("Тест на добавление в список Избранного")
@allure.description("Тест включает в себя добавление товара в избранное и соответствие"
"кол-ва добавленных товаров с фактическим в Избранном.")
@pytest.mark.ui
@pytest.mark.positive
def test_add_one_to_favs():
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    
    main_page = MainPage(driver)
    result_page = ResultPage(driver)
    fav_page = FavPage(driver)

    with allure.step("Принятие куки и поиск"):
        main_page.set_cookie_policy()
        main_page.search('Python')

    with allure.step("Добавить товары в Избранное"):
        result_page.add_to_fav()
    with allure.step("Открыть Избранное"):
        fav_page.get_to_fav()
        fav_page.count_favs()

    expected_count = 1
    actual_count_str = fav_page.count_favs()
    actual_count = int(actual_count_str)
    
    with allure.step("Кол-во добавленных в Избранное соответствует фактическому кол-ву в Избранном"):
        assert actual_count == expected_count




    



    
    

















