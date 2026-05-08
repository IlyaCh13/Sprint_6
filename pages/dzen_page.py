import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from locators.locators_dzen_page import DzenPageLocators


class DzenPage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Закрыть попап "Установить Яндекс Браузер", если он показался')
    def close_browser_popup(self):
        # На Дзене может появиться попап "Установить Яндекс Браузер" — закрываем его, если он есть
        try:
            decline_button = WebDriverWait(self.driver, 7).until(
                expected_conditions.element_to_be_clickable(DzenPageLocators.POPUP_DECLINE_BUTTON)
            )
            decline_button.click()
        except Exception:
            # Если попап не появился, просто продолжаем тест — игнорируем исключение
            pass

    def get_current_url(self):
        return self.driver.current_url
