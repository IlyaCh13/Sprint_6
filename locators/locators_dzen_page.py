from selenium.webdriver.common.by import By


class DzenPageLocators:
    # Кнопка "Нет, спасибо" в попапе "Установить Яндекс Браузер"
    POPUP_DECLINE_BUTTON = [By.XPATH, '//button[.//*[normalize-space(text())="Нет, спасибо"]]']
