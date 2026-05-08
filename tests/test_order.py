import allure
import pytest

from pages.landing_page import LandingPage
from pages.order_page import OrderPage
from data import ORDER_DATA_1, ORDER_DATA_2


class TestOrderScooter:

    # Параметризация теста для проверки заказа самоката через две разные кнопки "Заказать":
    # - в шапке (header) и в подвале (footer)
    @allure.title('Позитивный заказ самоката через кнопку "{entry_point}"')
    @pytest.mark.parametrize('entry_point, data', [
        ('header', ORDER_DATA_1),
        ('footer', ORDER_DATA_2),
    ])
    def test_order_positive_flow(self, driver, entry_point, data):
        # Открываем главную страницу и кликаем по нужной кнопке "Заказать" (точка входа)
        landing_page = LandingPage(driver)
        landing_page.open()

        # Кликаем по нужной кнопке "Заказать" (точка входа)
        if entry_point == 'header':
            landing_page.click_order_button_header()
        else:
            landing_page.click_order_button_footer()

        # Заполняем форму заказа в две страницы (это шаги по POM)
        order_page = OrderPage(driver)
        order_page.fill_order_step_1(
            data['name'],
            data['surname'],
            data['address'],
            data['station'],
            data['phone'],
        )
        order_page.fill_order_step_2(
            data['date'],
            data['period'],
            data['color'],
            data['comment'],
        )

        # Проверяем, что появилось всплывающее окно "Заказ оформлен"
        order_page.check_order_success()
