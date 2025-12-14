import requests
import pytest
import allure

BASE_URL = "https://www.labirint.ru/"

"""Вставить переменные из файла README.md"""
"""НЕГАТИВНЫЕ ТЕСТЫ НА КОД 400 ПАДАЮТ КАК И ПРИ РУЧНОМ ТЕСТИРОВАНИИ, БАГ-РЕПОРТЫ НА ЭТИ СЛУЧАИ ЗАВЕДЕНЫ В ФИНАЛЬНОМ ПРОЕКТЕ"""


@allure.severity("P2")
@allure.feature("Поиск")
@allure.story("Поиск товаров")
@allure.title("Поиск с кириллицей")
@pytest.mark.api
@pytest.mark.positive
def test_search_rus_200():
    r = requests.get(f"{BASE_URL}search/вино%20из%20одуванчиков",
                     headers=HEADERS
                     )

    assert r.status_code == 200, r.text

@allure.severity("P2")
@allure.feature("Поиск")
@allure.story("Поиск товаров")
@allure.title("Поиск с латиницей")
@pytest.mark.api
@pytest.mark.positive
def test_search_eng_200():
    r = requests.get(f"{BASE_URL}search/house%20of%20dragon",
                     headers=HEADERS
                     )

    assert r.status_code == 200, r.text

@allure.severity("P2")
@allure.feature("Поиск")
@allure.story("Поиск товаров")
@allure.title("Поиск с цифрами")
@pytest.mark.api
@pytest.mark.positive
def test_search_int_200():
    r = requests.get(f"{BASE_URL}search/my%20first%20123",
                     headers=HEADERS
                     )

    assert r.status_code == 200, r.text

@allure.severity("P2")
@allure.feature("Поиск")
@allure.story("Поиск товаров")
@allure.title("Поиск с рандомным набором символов")
@pytest.mark.api
@pytest.mark.negative
def test_search_random_400():
    r = requests.get(f"{BASE_URL}search/фовиафуаифуоиафугпаифупишфгпиш",
                     headers=HEADERS
                     )

    assert r.status_code == 400, r.text

@allure.severity("P2")
@allure.feature("Поиск")
@allure.story("Поиск товаров")
@allure.title("Пустой поиск")
@pytest.mark.api
@pytest.mark.negative
def test_search_empty_400():
    r = requests.get(f"{BASE_URL}search/",
                     headers=HEADERS
                     )

    assert r.status_code == 400, r.text
