import allure
from selenium.webdriver.common.keys import Keys

from pages.base_page import BasePage
from locators.locators_order_page import OrderPageLocators


class OrderPage(BasePage):

    # ---------- Первый шаг: "Для кого самокат" ----------

    @allure.step('Заполнить поле "Имя"')
    def set_name(self, name):
        # Дождёмся, пока загрузится первый шаг формы
        self.wait_and_find_element(OrderPageLocators.INPUT_NAME)
        self.fill_field(OrderPageLocators.INPUT_NAME, name)

    @allure.step('Заполнить поле "Фамилия"')
    def set_surname(self, surname):
        self.fill_field(OrderPageLocators.INPUT_SURNAME, surname)

    @allure.step('Заполнить поле "Адрес"')
    def set_address(self, address):
        self.fill_field(OrderPageLocators.INPUT_ADDRESS, address)

    @allure.step('Выбрать станцию метро')
    def set_metro_station(self, station):
        # Кликаем по полю, чтобы открыть выпадающий список
        self.click_on_element(OrderPageLocators.INPUT_METRO)
        # Вводим название станции, чтобы отфильтровать список
        self.fill_field(OrderPageLocators.INPUT_METRO, station)
        # Кликаем по нужному пункту в выпадающем списке
        by, value = OrderPageLocators.METRO_STATION
        station_locator = (by, value.format(station))
        self.click_on_element(station_locator)

    @allure.step('Заполнить поле "Телефон"')
    def set_phone(self, phone):
        self.fill_field(OrderPageLocators.INPUT_PHONE, phone)

    @allure.step('Кликнуть по кнопке "Далее"')
    def click_next_button(self):
        self.click_on_element(OrderPageLocators.BUTTON_NEXT)

    # ---------- Второй шаг: "Про аренду" ----------

    @allure.step('Выбрать дату доставки')
    def set_date(self, date):
        date_field = self.find_element(OrderPageLocators.INPUT_DATE)
        date_field.send_keys(date)
        date_field.send_keys(Keys.ENTER)

    @allure.step('Выбрать срок аренды')
    def set_rental_period(self, period):
        self.click_on_element(OrderPageLocators.DROPDOWN_RENTAL)
        by, value = OrderPageLocators.RENTAL_PERIOD
        period_locator = (by, value.format(period))
        self.click_on_element(period_locator)

    @allure.step('Выбрать цвет самоката')
    def set_color(self, color):
        # color = 'black' или 'grey' — это id чекбокса
        by, value = OrderPageLocators.COLOR_CHECKBOX
        color_locator = (by, value.format(color))
        self.click_on_element(color_locator)

    @allure.step('Заполнить поле "Комментарий"')
    def set_comment(self, comment):
        self.fill_field(OrderPageLocators.INPUT_COMMENT, comment)

    @allure.step('Кликнуть по кнопке "Заказать" в форме')
    def click_order_button(self):
        self.scroll_to_element(OrderPageLocators.ORDER_BUTTON)
        self.click_on_element(OrderPageLocators.ORDER_BUTTON)

    @allure.step('Подтвердить заказ кнопкой "Да"')
    def confirm_order(self):
        self.click_on_element(OrderPageLocators.MODAL_YES_BUTTON)

    @allure.step('Проверить, что появилось окно "Заказ оформлен"')
    def check_order_success(self):
        success_message = self.wait_and_find_element(OrderPageLocators.SUCCESS_MESSAGE)
        assert success_message.is_displayed(), 'Не появилось окно "Заказ оформлен"'

    # ---------- Шаги (по теории спринта 6: объединяем методы) ----------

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
