# pages/FaqPage_page.py
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class FaqPage(BasePage):
    FaqPage_CONTAINER = (By.CLASS_NAME, "accordion")
    FaqPage_ITEM = (By.CLASS_NAME, "accordion__item")
    QUESTION_BUTTON = (By.CLASS_NAME, "accordion__heading")
    ANSWER_PANEL = (By.CLASS_NAME, "accordion__panel")

    @allure.step("Нажатие на стрелочку вопроса раздела 'Вопросы о важном'")
    def click_question_by_index(self, index: int):
        items = self.find_elements(self.FaqPage_ITEM)
        assert index < len(items), f"Вопроса с индексом {index} не существует"
        button = items[index].find_element(*self.QUESTION_BUTTON)
        self.scroll_to_element(button)
        self.click_element(button)

    @allure.step("Получение ответа из развернутого ответа раздела 'Вопросы о важном'")
    def get_answer_text_by_index(self, index: int) -> str:
        items = self.find_elements(self.FaqPage_ITEM)
        panel = items[index].find_element(*self.ANSWER_PANEL)
        self.wait.until(EC.visibility_of(panel))
        return panel.text
