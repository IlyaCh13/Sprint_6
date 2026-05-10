from selenium.webdriver.common.by import By


class LandingPageLocators:
    # Кнопки "Заказать"
    ORDER_BUTTON_HEADER = [By.XPATH, '//div[starts-with(@class, "Header_Nav")]/button[text()="Заказать"]']
    ORDER_BUTTON_FOOTER = [By.XPATH, '//div[starts-with(@class, "Home_FinishButton")]/button[text()="Заказать"]']

    # Логотипы в шапке
    LOGO_SCOOTER = [By.XPATH, '//img[@alt="Scooter"]']
    LOGO_YANDEX = [By.XPATH, '//img[@alt="Yandex"]']

    # Раздел "Вопросы о важном"
    # Шаблоны: подставляется индекс вопроса 0..7
    FAQ_QUESTION = [By.ID, 'accordion__heading-{}']
    FAQ_ANSWER = [By.ID, 'accordion__panel-{}']

    # Последний вопрос — для прокрутки страницы до блока FAQ
    FAQ_LAST_QUESTION = [By.ID, 'accordion__heading-7']
