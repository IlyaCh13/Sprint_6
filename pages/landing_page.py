import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from locators.locators_landing_page import LandingPageLocators
from urls import BASE_URL


class LandingPage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Открыть главную страницу Самоката')
    def open(self):
        self.driver.get(BASE_URL)

    @allure.step('Прокрутить страницу до блока "Вопросы о важном"')
    def scroll_to_faq(self):
        last_question = self.driver.find_element(*LandingPageLocators.FAQ_LAST_QUESTION)
        self.driver.execute_script('arguments[0].scrollIntoView();', last_question)

    @allure.step('Кликнуть по вопросу №{question_num}')
    def click_question(self, question_num):
        # Подставляем номер вопроса в шаблон локатора
        by, value = LandingPageLocators.FAQ_QUESTION
        locator = (by, value.format(question_num))
        self.driver.find_element(*locator).click()

    @allure.step('Получить текст ответа на вопрос №{question_num}')
    def get_answer_text(self, question_num):
        by, value = LandingPageLocators.FAQ_ANSWER
        locator = (by, value.format(question_num))
        # Дожидаемся, что ответ стал видимым, и возвращаем его текст
        WebDriverWait(self.driver, 5).until(
            expected_conditions.visibility_of_element_located(locator)
        )
        return self.driver.find_element(*locator).text

    @allure.step('Кликнуть по кнопке "Заказать" в шапке')
    def click_order_button_header(self):
        self.driver.find_element(*LandingPageLocators.ORDER_BUTTON_HEADER).click()

    @allure.step('Кликнуть по кнопке "Заказать" внизу страницы')
    def click_order_button_footer(self):
        button = self.driver.find_element(*LandingPageLocators.ORDER_BUTTON_FOOTER)
        # Кнопка внизу может быть не видна, поэтому прокручиваем до неё и кликаем
        self.driver.execute_script('arguments[0].scrollIntoView();', button)
        button.click()

    @allure.step('Кликнуть по логотипу Самоката')
    def click_logo_scooter(self):
        self.driver.find_element(*LandingPageLocators.LOGO_SCOOTER).click()

    @allure.step('Кликнуть по логотипу Яндекса')
    def click_logo_yandex(self):
        self.driver.find_element(*LandingPageLocators.LOGO_YANDEX).click()

    def get_current_url(self):
        return self.driver.current_url
