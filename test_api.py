import requests
import pytest
import allure
import json

"""Функция для конфигурационного файла"""
def config_api():
    config_path = 'config.json'
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        pytest.fail

@pytest.fixture(scope="session")
def api_base_url():
    config_data = config_api()
    base_url = config_data.get("api_config", {}).get("base_url", "")
    return base_url

@pytest.fixture(scope="session")
def api_headers():
    config_data = config_api()
    return config_data.get("api_config", {}).get("headers", {})



@allure.severity("P2")
@allure.feature("Поиск")
@allure.story("Поиск товаров")
@allure.title("Поиск с кириллицей")
@pytest.mark.api
@pytest.mark.positive
def test_search_rus_200(api_base_url, api_headers):
    r = requests.get(f"{api_base_url}search/вино%20из%20одуванчиков",
                     headers=api_headers
                     )

    assert r.status_code == 200, r.text
    
    response_text = r.text
    expected_text = "вино из одуванчиков"
    
    assert expected_text in response_text

@allure.severity("P2")
@allure.feature("Поиск")
@allure.story("Поиск товаров")
@allure.title("Поиск с латиницей")
@pytest.mark.api
@pytest.mark.positive
def test_search_eng_200(api_base_url, api_headers):
    r = requests.get(f"{api_base_url}search/house%20of%20dragon",
                     headers=api_headers
                     )

    assert r.status_code == 200, r.text
    
    response_text = r.text
    expected_text = "house of dragon"
    
    assert expected_text in response_text

@allure.severity("P2")
@allure.feature("Поиск")
@allure.story("Поиск товаров")
@allure.title("Поиск с цифрами")
@pytest.mark.api
@pytest.mark.positive
def test_search_int_200(api_base_url, api_headers):
    r = requests.get(f"{api_base_url}search/my%20first%20123",
                     headers=api_headers
                     )

    assert r.status_code == 200, r.text

    response_text = r.text
    expected_text = "my first 123"
    
    assert expected_text in response_text

@allure.severity("P2")
@allure.feature("Поиск")
@allure.story("Поиск товаров")
@allure.title("Поиск с рандомным набором символов")
@pytest.mark.api
@pytest.mark.negative
def test_search_random_400(api_base_url, api_headers):
    r = requests.get(f"{api_base_url}search/фовиафуаифуоиафугпаифупишфгпиш",
                     headers=api_headers
                     )

    assert r.status_code == 400, r.text
    response_text = r.text
    expected_text = "Ничего не найдено"
    
    assert expected_text in response_text

@allure.severity("P2")
@allure.feature("Поиск")
@allure.story("Поиск товаров")
@allure.title("Пустой поиск")
@pytest.mark.api
@pytest.mark.negative
def test_search_empty_400(api_base_url, api_headers):
    r = requests.get(f"{api_base_url}search/",
                     headers=api_headers
                     )

    assert r.status_code == 400, r.text
    response_text = r.text
    expected_text = "Ничего не найдено"
    
    assert expected_text in response_text
