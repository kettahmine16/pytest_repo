В директории pytest_repo находятся UI и API тесты для функционального тестирования интернет-магазина "Лабиринт".
Является продолжением Финального проекта по ручному тестированию, почти все автотесты по функционалу обращаются к тест-кейсам из этого проекта:
https://shuuassur.yonote.ru/share/26165e93-b5e4-40b8-8212-c7432d1277bf

Все классы страниц сформированы в директории \pages и содержат в себе методы работы с необходимыми страницами сайтов, и необходимые локаторы для обозначения элементов страницы. Необходимые страницы заранее импортированы в тесты.

Для тест-рана API-тестов Лабиринта TOKEN не нужен.
ПЕРЕМЕННЫЕ ДЛЯ ФАЙЛА С АПИ ТЕСТАМИ test_api.py

USER_COOKIE = "UserSes=labkkvh5dbk2t3hnoc; PHPSESSID=8orjpf91q06ke9uln57a7b6iad"
USER_REQUESTED = "XMLHttpRequest"
HEADERS = {"user_x-requested-with": f"{USER_REQUESTED}"}

---------------

Для запуска тестов и формирования отчётов:

1. Перейти в нужную директорию: cd pytest_repo

2. Маркеры для запуска тестов:
Запуск UI тестов: pytest -m ui
Запуск API тестов: pytest -m api
Запуск всех тестов: pytest

3. Запуск тестов с сохранением отчёта Allure
pytest --alluredir allure-result
или python -m pytest --alluredir allure-result

В директории allure-result будут сохранятся логи о пройдённых тестах

3.1. Конвертация результатов теста в отчёт: allure serve allure-result

3.2. Для формирования результатов теста в HTML-отчёт: Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
Invoke-RestMethod -Uri https://get.scoop.sh | Invoke-Expression
 scoop install allure