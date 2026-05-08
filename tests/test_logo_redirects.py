import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from pages.landing_page import LandingPage
from pages.dzen_page import DzenPage
from urls import BASE_URL, DZEN_URL_PART


class TestLogoRedirects:

    @allure.title('Клик по логотипу Самоката со страницы заказа возвращает на главную')
    def test_scooter_logo_returns_to_home(self, driver):
        # Сначала уходим со страницы — нажимаем "Заказать" в шапке
        landing_page = LandingPage(driver)
        landing_page.open()
        landing_page.click_order_button_header()

        # Кликаем по логотипу Самоката
        landing_page.click_logo_scooter()

        # Проверяем, что вернулись на главную страницу — сравниваем текущий URL с базовым URL
        # rstrip('/') нужен для корректного сравнения URL, так как в некоторых случаях может быть лишний слэш в конце
        current_url = landing_page.get_current_url()
        assert current_url.rstrip('/') == BASE_URL.rstrip('/')

    @allure.title('Клик по логотипу Яндекса открывает Дзен в новой вкладке')
    def test_yandex_logo_opens_dzen(self, driver):
        landing_page = LandingPage(driver)
        landing_page.open()
        landing_page.click_logo_yandex()

        # Логотип Яндекса открывает Дзен в новой вкладке — переключаемся на неё
        WebDriverWait(driver, 10).until(expected_conditions.number_of_windows_to_be(2))
        driver.switch_to.window(driver.window_handles[1])

        # Дожидаемся, что URL новой вкладки содержит "dzen"
        WebDriverWait(driver, 10).until(expected_conditions.url_contains(DZEN_URL_PART))

        # На Дзене может появиться попап "Установить Яндекс Браузер" — закрываем его
        dzen_page = DzenPage(driver)
        dzen_page.close_browser_popup()

        # Проверяем, что URL содержит "dzen"
        assert DZEN_URL_PART in dzen_page.get_current_url()
