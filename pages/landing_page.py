import allure

from pages.base_page import BasePage
from locators.locators_landing_page import LandingPageLocators
from urls import BASE_URL


class LandingPage(BasePage):

    @allure.step('Открыть главную страницу Самоката')
    def open(self):
        self.go_to_url(BASE_URL)

    @allure.step('Прокрутить страницу до блока "Вопросы о важном"')
    def scroll_to_faq(self):
        self.scroll_to_element(LandingPageLocators.FAQ_LAST_QUESTION)

    @allure.step('Кликнуть по вопросу №{question_num}')
    def click_question(self, question_num):
        # Подставляем номер вопроса в шаблон локатора
        by, value = LandingPageLocators.FAQ_QUESTION
        locator = (by, value.format(question_num))
        self.click_on_element(locator)

    @allure.step('Получить текст ответа на вопрос №{question_num}')
    def get_answer_text(self, question_num):
        by, value = LandingPageLocators.FAQ_ANSWER
        locator = (by, value.format(question_num))
        return self.get_text(locator)

    @allure.step('Кликнуть по кнопке "Заказать" в шапке')
    def click_order_button_header(self):
        self.click_on_element(LandingPageLocators.ORDER_BUTTON_HEADER)

    @allure.step('Кликнуть по кнопке "Заказать" внизу страницы')
    def click_order_button_footer(self):
        # Прокрутим к кнопке: она находится за пределами видимой области
        self.scroll_to_element(LandingPageLocators.ORDER_BUTTON_FOOTER)
        self.click_on_element(LandingPageLocators.ORDER_BUTTON_FOOTER)

    @allure.step('Кликнуть по логотипу Самоката')
    def click_logo_scooter(self):
        self.click_on_element(LandingPageLocators.LOGO_SCOOTER)

    @allure.step('Кликнуть по логотипу Яндекса')
    def click_logo_yandex(self):
        self.click_on_element(LandingPageLocators.LOGO_YANDEX)
