import allure
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class HomePage(BasePage):
    ORDER_BUTTONS = (By.XPATH, "//button[text()='Заказать']")
    COOKIE_BUTTON = (By.ID, "rcc-confirm-button")

    @allure.step("Закрыт баннер куки")
    def close_cookie_banner(self):
        """Закрывает куки-баннер, если он появился."""
        try:
            cookie_btn = self.wait_for_clickable(self.COOKIE_BUTTON)
            self.click_element(cookie_btn)
        except TimeoutException:
            pass  # баннер отсутствует

    @allure.step("Нажатие на кнопку заказать")
    def click_order_button(self, position: str):
        buttons = self.find_elements(self.ORDER_BUTTONS)
        if position == "top":
            self.click_element(buttons[0])
        elif position == "bottom":
            self.click_element(buttons[-1])
        else:
            raise ValueError("position должен быть 'top' или 'bottom'")
