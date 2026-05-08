# Sprint_6 — Автотесты для сервиса «Яндекс.Самокат»
[qa-scooter.education-services.ru](https://qa-scooter.education-services.ru/)
с использованием Page Object Model, pytest и Allure.

## Что покрыто тестами

1. Раздел «Вопросы о важном» — отдельный тест на каждый из 8 вопросов. 
2. Позитивный сценарий заказа самоката — два набора данных, две точки входа
   (кнопка «Заказать» в шапке и внизу страницы).
3. Переходы по логотипам — клик по логотипу «Самоката» возвращает на главную,
   клик по логотипу Яндекса открывает Дзен в новой вкладке.

## Структура проекта
Sprint_6/
pages/                    # Page Object — классы страниц
   landing_page.py
   order_page.py
   dzen_page.py
locators/                 # Локаторы страниц
   locators_landing_page.py
   locators_order_page.py
   locators_dzen_page.py
tests/                    # Тесты
   test_faq.py
   test_order.py
   test_logo_redirects.py
allure_results/           # Отчёты Allure (генерируются автоматически)
conftest.py               # Фикстура драйвера
data.py                   # Тестовые данные
urls.py                   # URL'ы сервиса
README.md


## Установка и запуск
1. Установить Mozilla Firefox.
2. Установить зависимости:
pip install -r requirements.txt

3. Запустить тесты с генерацией Allure-отчёта:
pytest tests/ --alluredir=allure_results

4. Открыть Allure-отчёт:
allure serve allure_results

