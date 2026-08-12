import time

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from pages.base_page import BasePage


class OrderPage(BasePage):
    NAME_INPUT = (By.XPATH, "//input[@placeholder='* Имя']")
    SURNAME_INPUT = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS_INPUT = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_INPUT = (By.XPATH, "//input[@placeholder='* Станция метро']")
    PHONE_INPUT = (
        By.XPATH,
        "//input[@placeholder='* Телефон: на него позвонит курьер']",
    )
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")
    DATE_INPUT = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    RENTAL_PERIOD_DROPDOWN = (By.XPATH, "//div[contains(@class, 'Dropdown-control')]")
    RENTAL_PERIOD_OPTION = (
        By.XPATH,
        "//div[contains(@class, 'Dropdown-option') and text()='{}']",
    )
    COLOR_BLACK = (By.ID, "black")
    COLOR_GREY = (By.ID, "grey")
    COMMENT_INPUT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    FINAL_ORDER_BUTTON = (
        By.XPATH,
        "//div[contains(@class, 'Order_Buttons')]//button[text()='Заказать']",
    )
    CONFIRM_MODAL_BUTTON = (
        By.XPATH,
        "//div[contains(@class, 'Order_Modal')]//button[normalize-space()='Да']",
    )
    SUCCESS_MODAL_TEXT = (
        By.XPATH,
        "//div[contains(@class, 'Order_Modal')]//div[contains(@class, 'Order_Text')]",
    )

    @allure.step("Заполнение первой формы заказа самоката")
    def fill_first_form(self, name, surname, address, metro, phone):
        self.find_element(self.NAME_INPUT).send_keys(name)
        self.find_element(self.SURNAME_INPUT).send_keys(surname)
        self.find_element(self.ADDRESS_INPUT).send_keys(address)
        self._select_metro_station(metro)
        self.find_element(self.PHONE_INPUT).send_keys(phone)
        self.click_element(self.find_element(self.NEXT_BUTTON))

    def _select_metro_station(self, station_name):
        metro_input = self.find_element(self.METRO_INPUT)
        metro_input.click()
        metro_input.send_keys(station_name)
        option = self.wait_for_clickable(
            (
                By.XPATH,
                f"//div[contains(@class, 'Order_Text') and text()='{station_name}']",
            )
        )
        self.click_element(option)

    @allure.step("Заполнение первой формы заказа самоката")
    def fill_second_form(self, date, rental_period, color, comment=""):
        date_input = self.find_element(self.DATE_INPUT)
        date_input.click()
        date_input.send_keys(date)
        date_input.send_keys(Keys.RETURN)
        self.find_element(self.RENTAL_PERIOD_DROPDOWN).click()
        rental_option = self.wait_for_clickable(
            (
                By.XPATH,
                f"//div[contains(@class, 'Dropdown-option') and text()='{rental_period}']",
            )
        )
        self.click_element(rental_option)
        if color == "black":
            self.click_element(self.find_element(self.COLOR_BLACK))
        elif color == "grey":
            self.click_element(self.find_element(self.COLOR_GREY))
        else:
            raise ValueError("color должен быть 'black' или 'grey'")
        if comment:
            self.find_element(self.COMMENT_INPUT).send_keys(comment)
        self.click_element(self.find_element(self.FINAL_ORDER_BUTTON))

    @allure.step("Нажатие на кнопку 'Заказать'")
    def confirm_order(self):
        """
        Надёжно нажимает кнопку «Да» в модальном окне.
        Использует ожидание кликабельности и JS-клик при необходимости.
        """
        confirm_btn = self.wait_for_clickable(self.CONFIRM_MODAL_BUTTON)
        time.sleep(0.5)
        self.click_element(confirm_btn, use_js=True)

    @allure.step("Получение сообщения об удачном заказе")
    def get_success_message(self) -> str:
        return self.get_text(self.SUCCESS_MODAL_TEXT)
