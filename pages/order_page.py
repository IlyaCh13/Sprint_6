import allure
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from locators.locators_order_page import OrderPageLocators


class OrderPage:

    def __init__(self, driver):
        self.driver = driver

    # Первый шаг: "Для кого самокат" (личные данные и адрес)

    @allure.step('Заполнить поле "Имя"')
    def set_name(self, name):
        # Ждём, пока поле "Имя" станет видимым, чтобы не было проблем с загрузкой страницы
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(OrderPageLocators.INPUT_NAME)
        )
        self.driver.find_element(*OrderPageLocators.INPUT_NAME).send_keys(name)

    @allure.step('Заполнить поле "Фамилия"')
    def set_surname(self, surname):
        self.driver.find_element(*OrderPageLocators.INPUT_SURNAME).send_keys(surname)

    @allure.step('Заполнить поле "Адрес"')
    def set_address(self, address):
        self.driver.find_element(*OrderPageLocators.INPUT_ADDRESS).send_keys(address)

    @allure.step('Выбрать станцию метро')
    def set_metro_station(self, station):
        # Кликаем по полю "Станция метро", чтобы открыть выпадающий список
        self.driver.find_element(*OrderPageLocators.INPUT_METRO).click()
        # Вводим название станции в поле, чтобы отфильтровать список
        self.driver.find_element(*OrderPageLocators.INPUT_METRO).send_keys(station)
        # Ждём, пока нужная станция станет кликабельной, и кликаем по ней
        by, value = OrderPageLocators.METRO_STATION
        station_locator = (by, value.format(station))
        WebDriverWait(self.driver, 5).until(
            expected_conditions.element_to_be_clickable(station_locator)
        ).click()

    @allure.step('Заполнить поле "Телефон"')
    def set_phone(self, phone):
        self.driver.find_element(*OrderPageLocators.INPUT_PHONE).send_keys(phone)

    @allure.step('Кликнуть по кнопке "Далее"')
    def click_next_button(self):
        self.driver.find_element(*OrderPageLocators.BUTTON_NEXT).click()

    # Второй шаг: "Про аренду" (дата, срок, цвет, комментарий)

    @allure.step('Выбрать дату доставки')
    def set_date(self, date):
        date_field = self.driver.find_element(*OrderPageLocators.INPUT_DATE)
        date_field.send_keys(date)
        date_field.send_keys(Keys.ENTER)

    @allure.step('Выбрать срок аренды')
    def set_rental_period(self, period):
        self.driver.find_element(*OrderPageLocators.DROPDOWN_RENTAL).click()
        by, value = OrderPageLocators.RENTAL_PERIOD
        period_locator = (by, value.format(period))
        WebDriverWait(self.driver, 5).until(
            expected_conditions.element_to_be_clickable(period_locator)
        ).click()

    @allure.step('Выбрать цвет самоката')
    def set_color(self, color):
        # Подставляем название цвета в шаблон локатора чекбокса
        by, value = OrderPageLocators.COLOR_CHECKBOX
        color_locator = (by, value.format(color))
        self.driver.find_element(*color_locator).click()

    @allure.step('Заполнить поле "Комментарий"')
    def set_comment(self, comment):
        self.driver.find_element(*OrderPageLocators.INPUT_COMMENT).send_keys(comment)

    @allure.step('Кликнуть по кнопке "Заказать" в форме')
    def click_order_button(self):
        order_button = self.driver.find_element(*OrderPageLocators.ORDER_BUTTON)
        self.driver.execute_script('arguments[0].scrollIntoView();', order_button)
        order_button.click()

    @allure.step('Подтвердить заказ кнопкой "Да"')
    def confirm_order(self):
        WebDriverWait(self.driver, 5).until(
            expected_conditions.element_to_be_clickable(OrderPageLocators.MODAL_YES_BUTTON)
        ).click()

    @allure.step('Проверить, что появилось окно "Заказ оформлен"')
    def check_order_success(self):
        success_message = WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(OrderPageLocators.SUCCESS_MESSAGE)
        )
        assert success_message.is_displayed(), 'Не появилось окно "Заказ оформлен"'

    # Третий шаг: дополнительные методы для удобства тестов (например, заполнить обе страницы формы одним методом)

    @allure.step('Заполнить форму "Для кого самокат" и нажать "Далее"')
    def fill_order_step_1(self, name, surname, address, station, phone):
        self.set_name(name)
        self.set_surname(surname)
        self.set_address(address)
        self.set_metro_station(station)
        self.set_phone(phone)
        self.click_next_button()

    @allure.step('Заполнить форму "Про аренду" и оформить заказ')
    def fill_order_step_2(self, date, period, color, comment):
        self.set_date(date)
        self.set_rental_period(period)
        self.set_color(color)
        self.set_comment(comment)
        self.click_order_button()
        self.confirm_order()
