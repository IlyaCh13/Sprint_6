import allure
import pytest

from pages.landing_page import LandingPage
from data import FAQ_ANSWERS


class TestFaq:

    # Параметризация: один тест на каждый из 8 вопросов FAQ
    @allure.title('Проверка FAQ: вопрос №{question_num}')
    @pytest.mark.parametrize('question_num, expected_answer', list(enumerate(FAQ_ANSWERS)))
    def test_faq_answer_is_correct(self, driver, question_num, expected_answer):
        landing_page = LandingPage(driver)
        landing_page.open()
        landing_page.scroll_to_faq()
        landing_page.click_question(question_num)

        actual_answer = landing_page.get_answer_text(question_num)
        assert actual_answer == expected_answer
