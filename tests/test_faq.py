import allure
import pytest

from helpers.data import BaseURL, FaqData
from pages.faq_page import FaqPage


class TestFAQ:
    @allure.title("ПРоверка раздела 'Вопросы о важном'")
    @pytest.mark.parametrize("question_index, expected_answer", FaqData.FAQ_DATA)
    def test_faq_question_opens_correct_answer(
        self, driver, question_index, expected_answer
    ):
        """
        Тест проверяет, что при клике на стрелочку вопроса
        открывается соответствующий текст ответа.
        """
        faq_page = FaqPage(driver)
        faq_page.open(BaseURL.URL)
        faq_page.click_question_by_index(question_index)
        actual_answer = faq_page.get_answer_text_by_index(question_index)
        assert actual_answer == expected_answer, (
            f"Для вопроса {question_index} ожидался ответ: '{expected_answer}', "
            f"но получен: '{actual_answer}'"
        )
