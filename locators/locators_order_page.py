from selenium.webdriver.common.by import By


class OrderPageLocators:
    # Первый шаг: "Для кого самокат"
    INPUT_NAME = [By.XPATH, '//input[@placeholder="* Имя"]']
    INPUT_SURNAME = [By.XPATH, '//input[@placeholder="* Фамилия"]']
    INPUT_ADDRESS = [By.XPATH, '//input[@placeholder="* Адрес: куда привезти заказ"]']
    INPUT_METRO = [By.CLASS_NAME, 'select-search__input']
    INPUT_PHONE = [By.XPATH, '//input[@placeholder="* Телефон: на него позвонит курьер"]']
    BUTTON_NEXT = [By.XPATH, '//button[text()="Далее"]']

    # Шаблон: подставляется название станции метро
    METRO_STATION = [By.XPATH, '//div[contains(@class, "select-search__select")]//div[text()="{}"]']

    # Второй шаг: "Про аренду"
    INPUT_DATE = [By.XPATH, '//input[@placeholder="* Когда привезти самокат"]']
    DROPDOWN_RENTAL = [By.CLASS_NAME, 'Dropdown-placeholder']
    INPUT_COMMENT = [By.XPATH, '//input[@placeholder="Комментарий для курьера"]']
    ORDER_BUTTON = [By.XPATH, '//div[starts-with(@class, "Order_Buttons")]/button[text()="Заказать"]']

    # Шаблон: подставляется срок аренды ("сутки", "двое суток" и т.д.)
    RENTAL_PERIOD = [By.XPATH, '//div[contains(@class, "Dropdown-option") and text()="{}"]']

    # Шаблон: подставляется значение цвета ("black" или "grey")
    COLOR_CHECKBOX = [By.ID, '{}']

    # Модальные окна
    MODAL_YES_BUTTON = [By.XPATH, '//button[text()="Да"]']
    SUCCESS_MESSAGE = [By.XPATH, '//div[contains(text(), "Заказ оформлен")]']
