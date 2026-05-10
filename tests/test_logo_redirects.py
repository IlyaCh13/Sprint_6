import allure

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

        # Проверяем, что вернулись на главную страницу
        # rstrip('/') нужен потому что в URL может быть слэш в конце, а может и не быть
        current_url = landing_page.get_current_url()
        assert current_url.rstrip('/') == BASE_URL.rstrip('/')

    @allure.title('Клик по логотипу Яндекса открывает Дзен в новой вкладке')
    def test_yandex_logo_opens_dzen(self, driver):
        landing_page = LandingPage(driver)
        landing_page.open()
        landing_page.click_logo_yandex()

        # Переключение на новую вкладку и ожидание URL — внутри методов DzenPage,
        # в тесте к driver напрямую не обращаемся
        dzen_page = DzenPage(driver)
        dzen_page.switch_to_dzen_tab()

        # На Дзене может появиться попап "Установить Яндекс Браузер" — закрываем его
        dzen_page.close_browser_popup()

        # Проверяем, что URL содержит "dzen"
        dzen_page.check_url_contains(DZEN_URL_PART)
