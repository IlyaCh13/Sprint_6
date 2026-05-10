import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions


class BasePage:
    # Базовый класс для всех страниц.
    # Содержит общие методы: найти элемент, кликнуть, заполнить поле и т.д.

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Перейти по ссылке')
    def go_to_url(self, url):
        self.driver.get(url)

    @allure.step('Найти элемент')
    def find_element(self, locator):
        return self.driver.find_element(*locator)

    @allure.step('Найти элемент с ожиданием появления')
    def wait_and_find_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            expected_conditions.visibility_of_element_located(locator)
        )

    @allure.step('Дождаться, пока элемент станет кликабельным')
    def wait_element_clickable(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            expected_conditions.element_to_be_clickable(locator)
        )

    @allure.step('Кликнуть по элементу')
    def click_on_element(self, locator):
        self.wait_element_clickable(locator).click()

    @allure.step('Заполнить поле')
    def fill_field(self, locator, value):
        self.find_element(locator).send_keys(value)

    @allure.step('Получить текст элемента')
    def get_text(self, locator):
        return self.wait_and_find_element(locator).text

    @allure.step('Прокрутить страницу до элемента')
    def scroll_to_element(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script('arguments[0].scrollIntoView();', element)

    @allure.step('Получить текущий URL')
    def get_current_url(self):
        return self.driver.current_url

    @allure.step('Дождаться, пока количество открытых окон станет {windows_count}')
    def wait_number_of_windows(self, windows_count, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            expected_conditions.number_of_windows_to_be(windows_count)
        )

    @allure.step('Переключиться на вкладку с индексом {index}')
    def switch_to_window(self, index):
        self.driver.switch_to.window(self.driver.window_handles[index])

    @allure.step('Дождаться, пока URL будет содержать "{url_part}"')
    def wait_url_contains(self, url_part, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            expected_conditions.url_contains(url_part)
        )
