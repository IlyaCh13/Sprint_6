import allure

from pages.base_page import BasePage
from locators.locators_dzen_page import DzenPageLocators
from urls import DZEN_URL_PART


class DzenPage(BasePage):

    @allure.step('Перейти на новую вкладку и дождаться загрузки Дзена')
    def switch_to_dzen_tab(self):
        # Логотип Яндекса открывает Дзен в новой вкладке.
        # Ждём, пока появится вторая вкладка, переключаемся на неё
        # и ждём, пока URL начнёт содержать "dzen".
        self.wait_number_of_windows(2)
        self.switch_to_window(1)
        self.wait_url_contains(DZEN_URL_PART)

    @allure.step('Закрыть попап "Установить Яндекс Браузер", если он показался')
    def close_browser_popup(self):
        # Попап появляется не всегда, поэтому ловим его через try/except
        try:
            self.click_on_element(DzenPageLocators.POPUP_DECLINE_BUTTON)
        except Exception:
            # Попапа нет — это нормально, идём дальше
            pass

    @allure.step('Проверить, что URL содержит "{url_part}"')
    def check_url_contains(self, url_part):
        assert url_part in self.get_current_url(), (
            f'URL не содержит "{url_part}". Текущий URL: {self.get_current_url()}'
        )
